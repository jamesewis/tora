#!/usr/bin/env python3
"""Dump visible text of a page: python3 text.py URL [max_chars]"""
import re, subprocess, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
url = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
raw = subprocess.run(["curl", "-sS", "-L", "-m", "25", "-A", UA, url], capture_output=True).stdout
body = raw.decode("utf-8", "replace")
if "windows-1251" in body[:3000].lower():
    body = raw.decode("cp1251", "replace")
text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
text = re.sub(r"<[^>]+>", " ", text)
text = re.sub(r"&nbsp;|&#160;", " ", text)
print(re.sub(r"\s+", " ", text)[:limit])
print("--- legal:", sorted(set(re.findall(r"(?:ИНН|ОГРН(?:ИП)?)\D{0,5}\d{10,15}|(?:ООО|ИП)\s+[«\"A-ЯЁа-яёA-Za-z .]{3,50}", body)))[:8])
print("--- wp:", sorted(set(re.findall(r"wp-content/(?:themes|plugins)/([\w\-]+)", body)))[:25])
