#!/usr/bin/env python3
"""Build-tree integrity gates for mejorconexion.mx (run in CI after `hugo`).

Usage: python3 scripts/check_build.py public

Fails (exit 1) when, on any non-stub HTML page:
  * an internal href points at a path that does not exist in the build
    (with uglyURLs the section hubs are /section.html — a /section/ link is a 403 on the live server;
     the main menu shipped such links for months: audit 2027-01-01),
  * an <img src> does not resolve to a file in the build (70 broken images on 36 pages in the same audit),
  * the page does not have exactly one <h1>.
External http(s) links and images are not checked here (they need the network).
"""
import os, re, sys
from urllib.parse import unquote, urljoin

root = sys.argv[1] if len(sys.argv) > 1 else "public"
files = set()
for r, _, fs in os.walk(root):
    for f in fs:
        files.add(os.path.relpath(os.path.join(r, f), root))

def exists(path: str) -> bool:
    path = unquote(path).lstrip("/").split("?")[0].split("#")[0]
    if path == "":
        return "index.html" in files
    if path.endswith("/"):
        return path + "index.html" in files
    return path in files

href_re = re.compile(r'href=(?:"([^"]+)"|([^\s>]+))')
src_re = re.compile(r'<img\b[^>]*?\ssrc=(?:"([^"]+)"|([^\s>]+))', re.I)
broken_links, broken_imgs, bad_h1 = {}, {}, {}
pages = 0
for p in sorted(files):
    if not p.endswith(".html"):
        continue
    h = open(os.path.join(root, p), encoding="utf-8", errors="ignore").read()
    if "http-equiv=refresh" in h:  # alias redirect stubs carry no nav
        continue
    pages += 1
    base = "https://x/" + ("" if p == "index.html" else p)
    for rx, bucket in ((href_re, broken_links), (src_re, broken_imgs)):
        for m in rx.finditer(h):
            u = (m.group(1) or m.group(2)).strip()
            if u.startswith(("#", "mailto:", "tel:", "data:")):
                continue
            if u.startswith("http"):
                if "mejorconexion.mx" not in u:
                    continue
                u = u.split("mejorconexion.mx", 1)[1]
            if not u.startswith("/"):
                u = urljoin(base, u).split("https://x", 1)[1]
            if not exists(u):
                bucket.setdefault(u, set()).add(p)
    n = len(re.findall(r"<h1[\s>]", h))
    if n != 1:
        bad_h1[p] = n

print(f"pages checked: {pages} | broken internal link targets: {len(broken_links)} | "
      f"broken image srcs: {len(broken_imgs)} | pages without exactly one <h1>: {len(bad_h1)}")
for bucket, label in ((broken_links, "LINK"), (broken_imgs, "IMG")):
    for u, ps in sorted(bucket.items())[:25]:
        print(f"  {label} {u} <- {sorted(ps)[:2]}")
for p, n in sorted(bad_h1.items())[:25]:
    print(f"  H1 x{n} {p}")
sys.exit(1 if (broken_links or broken_imgs or bad_h1) else 0)
