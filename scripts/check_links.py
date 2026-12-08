#!/usr/bin/env python3
"""Check every http(s) link in a markdown file or a plain list of URLs. Prints: status | url | <title>.
Usage: python3 scripts/check_links.py README.md   (exit 1 if any link is not 2xx/3xx)"""
import re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=20) as r:
            b = r.read(200000).decode("utf-8", "replace")
            m = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I)
            return r.status, u, " ".join((m.group(1) if m else "").split())[:70]
    except urllib.error.HTTPError as e:
        return e.code, u, ""
    except Exception as e:
        return 0, u, str(e)[:50]
def main(p):
    txt = open(p).read()
    urls = sorted(set(re.findall(r"https?://[^\s)>\]\"']+", txt)))
    bad = 0
    with ThreadPoolExecutor(8) as ex:
        for st, u, t in ex.map(get, urls):
            print("%s | %s | %s" % (st, u, t))
            bad += not (200 <= st < 400)
    print("%d links, %d not ok" % (len(urls), bad))
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
