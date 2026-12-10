"""Site validator: run before every push.

    python tools/validate.py

Static checks over every tracked page (no network, standard library only). Exits 1 if any ERROR is
found; WARN lines are worth a look but do not fail. Checks:

- SEO: one title (<=60) and description (70-160) per page, no duplicates, one canonical equal to the
  page's own https URL, og:url = canonical, OG/Twitter tags, og:image file exists, exactly one H1,
  no noindex on content pages, robots.txt does not block live pages.
- Redirect stubs: noindex, canonical + meta refresh to a live page, not in sitemap, nobody links to them.
- Sitemap: lists exactly the live pages; every <loc> file exists.
- Schema: every JSON-LD block parses; FAQPage questions all appear on the page.
- Links: every internal href/src resolves to a file; no links to stubs; every page reachable from the
  homepage within 3 clicks; every service page and article has >= 2 in-body links in.
- Accessibility: html lang, img alt, img width/height, labelled form fields, heading levels do not
  skip (aria-level counts), no duplicate ids.
- Icons: every fa-* icon used in HTML is defined in assets/css/icons.css; no Font Awesome CDN.
- Images: every srcset candidate exists.
- Copy rules (CLAUDE.md): no em dashes, no PKR/rupee amounts.
"""
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict, deque
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://open-agent.agency/"
SKIP = {"google3cef563566032184.html"}
sys.path.insert(0, os.path.join(ROOT, "tools"))
from services_data import REDIRECTS, OLD_URLS  # noqa: E402

STUBS = {f"services/{old}.html" for old in REDIRECTS} | set(OLD_URLS)  # redirect stubs

errors, warns = [], []


def err(page, msg): errors.append(f"ERROR {page}: {msg}")


def warn(page, msg): warns.append(f"WARN  {page}: {msg}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None; self._t = False; self.metas = []; self.links = []; self.anchors = []; self.srcs = []
        self.imgs = []; self.heads = []; self._h = None; self.ld = []; self._ld = False; self.ids = Counter()
        self.lang = None; self.inputs = []; self.label_for = set(); self._label = 0; self._chrome = 0
        self._a = None; self.icons = set(); self.srcsets = []

    def handle_starttag(self, t, a):
        d = dict(a)
        if d.get("id"): self.ids[d["id"]] += 1
        cls = d.get("class") or ""
        self.icons.update(c for c in cls.split() if c.startswith("fa-") and c not in ("fa-solid", "fa-regular", "fa-brands"))
        if t in ("header", "footer", "nav", "aside"): self._chrome += 1
        if t == "html": self.lang = d.get("lang")
        elif t == "title": self._t = True; self.title = ""
        elif t == "meta": self.metas.append(d)
        elif t == "link": self.links.append(d); d.get("href") and self.srcs.append(d["href"])
        elif t == "a":
            self._a = [d.get("href"), "", self._chrome > 0]
        elif t == "img":
            self.imgs.append(d); self.srcs.append(d.get("src"))
            if d.get("srcset"): self.srcsets.append(d["srcset"])
        elif t in ("source", "video"):
            for k in ("src", "poster"):
                if d.get(k): self.srcs.append(d[k])
        elif t == "script":
            if d.get("type") == "application/ld+json": self._ld = True; self._buf = ""
            if d.get("src"): self.srcs.append(d["src"])
        elif t == "label":
            self._label += 1
            if d.get("for"): self.label_for.add(d["for"])
        elif t in ("input", "select", "textarea"):
            self.inputs.append((d, self._label > 0))
        if re.fullmatch(r"h[1-6]", t) or d.get("role") == "heading":
            lvl = int(d.get("aria-level") or t[1])
            self._h = [lvl, ""]

    def handle_endtag(self, t):
        if t in ("header", "footer", "nav", "aside"): self._chrome -= 1
        if t == "title": self._t = False
        elif t == "script" and self._ld: self.ld.append(self._buf); self._ld = False
        elif t == "label": self._label -= 1
        elif t == "a" and self._a: self.anchors.append(tuple(self._a)); self._a = None
        if re.fullmatch(r"h[1-6]", t) and self._h: self.heads.append((self._h[0], self._h[1].strip())); self._h = None

    def handle_data(self, x):
        if self._t: self.title += x
        if self._ld: self._buf += x
        if self._h: self._h[1] += x
        if self._a: self._a[1] += x


def tracked():
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "*.html"], capture_output=True, text=True).stdout.split()
    return [f for f in out if f not in SKIP and not f.startswith("tools/")]


def resolve(page, href):
    if not href: return None
    if href.startswith(SITE): href = "/" + href[len(SITE):]
    if href.startswith(("http:", "https:", "mailto:", "tel:", "#", "javascript:", "data:", "//")): return None
    href = href.split("#")[0].split("?")[0]
    if not href: return None
    if href.startswith("/"): t = href[1:]
    else: t = os.path.normpath(os.path.join(os.path.dirname(page), href)).replace("\\", "/")
    if t in ("", "."): t = "index.html"
    if t.endswith("/"): t += "index.html"
    return t


def main():
    files = tracked()
    parsed = {}
    for f in files:
        src = open(os.path.join(ROOT, f), encoding="utf-8").read()
        p = Page(); p.feed(src); p.src = src; parsed[f] = p
    live = [f for f in files if f not in STUBS and f != "404.html"]

    # robots.txt
    robots = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
    dis = [l.split(":", 1)[1].strip() for l in robots.splitlines() if l.lower().startswith("disallow:")]
    for f in live:
        if any(d and ("/" + f).startswith(d) for d in dis): err("robots.txt", f"blocks live page {f}")
    if f"Sitemap: {SITE}sitemap.xml" not in robots: err("robots.txt", "no Sitemap line")

    titles, descs = defaultdict(list), defaultdict(list)
    for f, p in parsed.items():
        m = {(d.get("name") or d.get("property") or "").lower(): d.get("content") or "" for d in p.metas}
        canon = [l.get("href") for l in p.links if (l.get("rel") or "") == "canonical"]
        if not p.lang: err(f, "no <html lang>")
        if f in STUBS:
            if "noindex" not in m.get("robots", ""): err(f, "stub without noindex")
            if not any((d.get("http-equiv") or "").lower() == "refresh" for d in p.metas): err(f, "stub without meta refresh")
            if len(canon) != 1 or resolve(f, canon[0]) not in live: err(f, "stub canonical does not point to a live page")
            continue
        if f == "404.html": continue
        if "noindex" in m.get("robots", ""): err(f, "noindex on a live page")
        t = (p.title or "").strip(); d = m.get("description", "")
        if not t: err(f, "missing <title>")
        elif len(html.unescape(t)) > 60: err(f, f"title {len(t)} chars")
        if not d: err(f, "missing meta description")
        elif not 70 <= len(d) <= 160: err(f, f"description {len(d)} chars")
        titles[t].append(f); descs[d].append(f)
        want = SITE + ("" if f == "index.html" else f)
        if len(canon) != 1: err(f, f"{len(canon)} canonical tags")
        elif canon[0] != want: err(f, f"canonical {canon[0]} != {want}")
        if m.get("og:url") and m["og:url"] != want: err(f, f"og:url {m['og:url']} != canonical")
        for k in ("og:title", "og:description", "og:image", "twitter:card"):
            if not m.get(k): err(f, f"missing {k}")
        og = m.get("og:image", "")
        if og.startswith(SITE) and not os.path.exists(os.path.join(ROOT, og[len(SITE):])): err(f, f"og:image file missing {og}")
        h1 = [h for h in p.heads if h[0] == 1]
        if len(h1) != 1: err(f, f"{len(h1)} H1 headings")
        prev = 0
        for lvl, txt in p.heads:
            if prev and lvl > prev + 1: warn(f, f"heading skips h{prev} -> h{lvl} ({txt[:40]})")
            prev = lvl
        for i, block in enumerate(p.ld):
            try:
                j = json.loads(block)
            except ValueError as e:
                err(f, f"JSON-LD block {i} does not parse: {e}"); continue
            nodes = j.get("@graph", [j]) if isinstance(j, dict) else j
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") == "FAQPage":
                    vis = html.unescape(re.sub(r"<[^>]+>", " ", p.src))
                    vis = re.sub(r"\s+", " ", vis)
                    for q in n.get("mainEntity", []):
                        if re.sub(r"\s+", " ", q["name"]) not in vis: err(f, f"FAQ schema question not on page: {q['name'][:50]}")
        if "—" in re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", p.src): err(f, "em dash in page")
        if re.search(r"\b(PKR|Rs\.?\s?\d|rupees?)\b", p.src, re.I): err(f, "rupee amount in page")
        for k, v in p.ids.items():
            if v > 1: err(f, f"duplicate id '{k}' x{v}")
        for im in p.imgs:
            if im.get("alt") is None: err(f, f"img without alt {im.get('src')}")
            if not (im.get("width") and im.get("height")): warn(f, f"img without width/height {im.get('src')}")
        for d_, in_label in p.inputs:
            if d_.get("type") in ("hidden", "submit", "button"): continue
            if not (in_label or d_.get("id") in p.label_for or d_.get("aria-label") or d_.get("aria-labelledby")):
                err(f, f"form field without label: {d_.get('name') or d_.get('id')}")
    for t, fs in titles.items():
        if len(fs) > 1: err("*", f"duplicate title on {fs}")
    for d, fs in descs.items():
        if len(fs) > 1: err("*", f"duplicate description on {fs}")

    # links, resources, click depth, contextual links
    edges, ctx_in = defaultdict(set), defaultdict(set)
    for f, p in parsed.items():
        for href, _txt, chrome in p.anchors:
            t = resolve(f, href)
            if not t: continue
            if not os.path.exists(os.path.join(ROOT, t)): err(f, f"broken link {href}"); continue
            if t in STUBS and f not in STUBS: err(f, f"links to redirect stub {href}")
            if t.endswith(".html") and t != f:
                edges[f].add(t)
                if not chrome: ctx_in[t].add(f)
        for s in p.srcs:
            t = resolve(f, s)
            if t and not os.path.exists(os.path.join(ROOT, t)): err(f, f"missing file {s}")
        for ss in p.srcsets:
            for cand in ss.split(","):
                t = resolve(f, cand.strip().split(" ")[0])
                if t and not os.path.exists(os.path.join(ROOT, t)): err(f, f"srcset file missing {cand.strip()}")
    depth = {"index.html": 0}; q = deque(["index.html"])
    while q:
        u = q.popleft()
        for v in edges[u]:
            if v not in depth: depth[v] = depth[u] + 1; q.append(v)
    for f in live:
        if f not in depth: err(f, "not reachable from the homepage")
        elif depth[f] > 3: warn(f, f"click depth {depth[f]}")
        if f.startswith(("services/", "blog/")) and len(ctx_in[f]) < 2:
            warn(f, f"only {len(ctx_in[f])} in-body links point here")

    # sitemap
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    locs = [l[len(SITE):] or "index.html" for l in re.findall(r"<loc>(.*?)</loc>", sm)]
    for l in locs:
        if not os.path.exists(os.path.join(ROOT, l)): err("sitemap.xml", f"lists missing file {l}")
        if l in STUBS: err("sitemap.xml", f"lists redirect stub {l}")
    for f in live:
        if f not in locs: err("sitemap.xml", f"missing live page {f}")

    # icons
    css = open(os.path.join(ROOT, "assets/css/icons.css"), encoding="utf-8").read()
    defined = set(re.findall(r"\.(fa-[a-z0-9-]+)[:{]", css))
    used = set().union(*(p.icons for p in parsed.values()))
    for i in sorted(used - defined - {"sv-more-arrow"}):
        err("icons", f"{i} is used but not in icons.css (add it to tools/build_icons.py)")
    for f, p in parsed.items():
        if "font-awesome" in p.src: err(f, "still loads Font Awesome from a CDN")

    for line in warns: print(line)
    for line in errors: print(line)
    print(f"\n{len(parsed)} pages checked ({len(live)} live, {len(STUBS)} stubs): {len(errors)} errors, {len(warns)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
