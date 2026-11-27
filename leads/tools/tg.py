#!/usr/bin/env python3
"""Check Telegram handles: python3 tg.py handle [handle...]"""
import html, re, subprocess, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

def grab(pat, body):
    m = re.search(pat, body, re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else None

for h in sys.argv[1:]:
    body = subprocess.run(["curl", "-sS", "-L", "-m", "20", "-A", UA, "https://t.me/" + h.lstrip("@")],
                          capture_output=True).stdout.decode("utf-8", "replace")
    title = grab(r'class="tgme_page_title"[^>]*>(.*?)</div>', body)
    extra = grab(r'class="tgme_page_extra"[^>]*>(.*?)</div>', body)
    desc = grab(r'class="tgme_page_description[^"]*"[^>]*>(.*?)</div>', body)
    if not title:
        print(f"{h}: NOT FOUND (no such public channel/user)")
    else:
        print(f"{h}: {title} | {extra} | {(desc or '')[:230]}")
