"""Tell IndexNow engines (Bing, Yandex, Naver, Seznam) that pages changed. Run after a push is live.

    python tools/indexnow.py                      # every URL in sitemap.xml
    python tools/indexnow.py blog/speed-to-lead.html services/meta-ads.html

The key file is <key>.txt in the repo root (it must stay there and be served by the site).
Google does not use IndexNow. Standard library only. Exits 1 if the submission is refused.
"""
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "open-agent.agency"
SITE = f"https://{HOST}/"


def key():
    for path in glob.glob(os.path.join(ROOT, "*.txt")):
        name = os.path.basename(path)[:-4]
        if re.fullmatch(r"[0-9a-f]{32}", name):
            with open(path, encoding="utf-8") as f:
                if f.read().strip() == name:
                    return name
    sys.exit("No IndexNow key file (<32 hex chars>.txt) found in the repo root.")


def urls(args):
    if args:
        return [SITE + a.lstrip("/").replace("\\", "/") for a in args]
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        return re.findall(r"<loc>([^<]+)</loc>", f.read())


def main():
    k = key()
    body = {"host": HOST, "key": k, "keyLocation": f"{SITE}{k}.txt", "urlList": urls(sys.argv[1:])}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: {r.status} for {len(body['urlList'])} URLs")
    except urllib.error.HTTPError as e:
        print(f"IndexNow refused: {e.code} {e.read().decode('utf-8', 'ignore')[:300]}")
        sys.exit(1)


if __name__ == "__main__":
    main()
