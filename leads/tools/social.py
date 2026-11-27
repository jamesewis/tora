#!/usr/bin/env python3
"""Collect messenger/social/email links: python3 social.py URL [URL...]"""
import re, subprocess, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
PAT = re.compile(
    r"(?:https?:)?//(?:www\.)?(?:t\.me|telegram\.me|tg://resolve\?domain=|vk\.com|vk\.ru|vk\.me|wa\.me|api\.whatsapp\.com|"
    r"instagram\.com|ok\.ru|max\.ru|youtube\.com|rutube\.ru|dzen\.ru|taplink\.cc)[/\w.\-+?=&%@]*", re.I)
MAIL = re.compile(r"[\w.\-]+@[\w\-]+\.[a-zа-я.\-]{2,}", re.I)
PHONE = re.compile(r"(?:\+7|8)[\s(\-]*\d{3}[\s)\-]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")

for url in sys.argv[1:]:
    p = subprocess.run(["curl", "-sS", "-L", "-m", "20", "-A", UA, "-w", "\n%{http_code}", url], capture_output=True)
    raw = p.stdout
    body = raw.decode("utf-8", "replace")
    if "windows-1251" in body[:3000].lower():
        body = raw.decode("cp1251", "replace")
    code = body.rsplit("\n", 1)[-1] if body else "ERR"
    links = sorted({m.group(0).rstrip("/").replace("https:", "").replace("http:", "").lstrip("/") for m in PAT.finditer(body)})
    links = [l for l in links if not re.search(r"share|widget|js/api|rtrg|video_ext|/embed|sharer", l)]
    mails = sorted({m for m in MAIL.findall(body) if not re.search(r"\.(png|jpg|jpeg|gif|svg|webp|js|css)$|@\d|sentry|example|wixpress", m, re.I)})
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    phones = sorted(set(PHONE.findall(text)))[:6]
    print(f"## {url} [{code}]\n  links: {links[:14]}\n  mails: {mails[:6]}\n  phones: {phones}")
