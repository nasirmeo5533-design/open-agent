"""Production check: run after a deploy.

    python tools/check_live.py

1. Every tracked page, stylesheet, script and image on https://open-agent.agency is byte-identical to the
   committed file (so `python tools/validate.py` results hold for production).
2. HTTP behaviour: sitemap URLs 200, canonical in the served HTML equals the URL, JSON-LD parses,
   redirect stubs point (canonical + refresh) to a 200 page, http/www variants 301 to https apex,
   unknown paths 404, robots.txt served as committed, private files 404.
Standard library only. Exits 1 on any failure.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://open-agent.agency/"
PRIVATE = ["CLAUDE.md", "AGENTS.md", "MASTER_AUDIT.md", "AUDIT_PROGRESS.md", "FINAL_VALIDATION_REPORT.md",
           "WEBSITE_ARCHITECTURE.md", "reports/", ".claude/settings.json", ".git/config", "versions/"]
fails = []


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def get(url, follow=True):
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": "open-agent-site-check/1.0", "Cache-Control": "no-cache"})
    try:
        with opener.open(req, timeout=30) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read() if e.fp else b"", dict(e.headers or {})


def committed(path):
    return subprocess.run(["git", "-C", ROOT, "show", f"HEAD:{path}"], capture_output=True).stdout


def check_file(path):
    status, body, _ = get(SITE + path + "?nocache=" + hashlib.md5(path.encode()).hexdigest()[:6])
    if status != 200:
        return f"{path}: HTTP {status}"
    if body.replace(b"\r\n", b"\n") != committed(path).replace(b"\r\n", b"\n"):
        return f"{path}: production differs from HEAD (deploy not finished or stale)"
    return None


def main():
    files = subprocess.run(["git", "-C", ROOT, "ls-files"], capture_output=True, text=True).stdout.split()
    files = [f for f in files if re.search(r"\.(html|css|js|xml|txt|webp|ico)$", f)
             and not f.startswith("tools/") and f != "google3cef563566032184.html"]
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(check_file, files):
            if r: fails.append(r)
    print(f"{len(files)} files compared with HEAD")

    sm = committed("sitemap.xml").decode()
    for url in re.findall(r"<loc>(.*?)</loc>", sm):
        status, body, _ = get(url)
        if status != 200: fails.append(f"{url}: HTTP {status}"); continue
        h = body.decode("utf-8", "replace")
        canon = re.findall(r'<link rel="canonical" href="([^"]+)"', h)
        if canon != [url]: fails.append(f"{url}: canonical {canon}")
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try: json.loads(block)
            except ValueError: fails.append(f"{url}: JSON-LD does not parse")
    print("sitemap URLs checked")

    from services_data import REDIRECTS  # noqa: E402
    for old, new in REDIRECTS.items():
        url = f"{SITE}services/{old}.html"
        status, body, _ = get(url)
        h = body.decode("utf-8", "replace")
        target = f"{SITE}services/{new}.html"
        if status != 200 or "noindex" not in h or f'href="{target}"' not in h or f"url=../services/{new}.html" not in h:
            fails.append(f"stub {old}: status {status}, expected noindex + canonical/refresh to {new}")
        elif get(target)[0] != 200:
            fails.append(f"stub {old}: target {target} not 200")
    from services_data import OLD_URLS  # noqa: E402
    for path, target in OLD_URLS.items():
        url = SITE + (path[:-len("index.html")] if path.endswith("/index.html") else path)
        status, body, _ = get(url)
        h = body.decode("utf-8", "replace")
        if status != 200 or f"url={SITE}{target}" not in h:
            fails.append(f"old URL {url}: status {status}, expected refresh to {target}")
    print("redirect stubs checked")

    for url in ("http://open-agent.agency/", "https://www.open-agent.agency/", "http://www.open-agent.agency/"):
        status, _, hd = get(url, follow=False)
        loc = hd.get("Location") or hd.get("location")
        if status != 301 or loc != SITE: fails.append(f"{url}: {status} -> {loc}")
    if get(SITE + "this-page-does-not-exist-xyz")[0] != 404: fails.append("unknown path does not return 404")
    if get(SITE + "robots.txt")[1].replace(b"\r\n", b"\n") != committed("robots.txt").replace(b"\r\n", b"\n"):
        fails.append("robots.txt differs from HEAD")
    for p in PRIVATE:
        if get(SITE + p)[0] != 404: fails.append(f"private path {p} is publicly served")
    print("redirects, 404s, robots.txt and private paths checked")

    for f in fails: print("FAIL", f)
    print(f"\n{len(fails)} failures")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    main()
