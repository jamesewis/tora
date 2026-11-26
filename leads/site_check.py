#!/usr/bin/env python3
"""Quick website quality probe: python3 check.py domain [domain...]"""
import re, subprocess, sys, json, os, tempfile

BODY = os.path.join(tempfile.mkdtemp(prefix="probe"), "body")

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

def fetch(url):
    p = subprocess.run(["curl", "-sS", "-L", "-m", "20", "-A", UA, "-o", BODY, "-w",
                        "%{http_code} %{url_effective} %{time_total} %{size_download}", url],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None, p.stderr.strip()[:120]
    try:
        body = open(BODY, "rb").read().decode("utf-8", "replace")
    except Exception:
        body = ""
    return p.stdout, body

def probe(d):
    r = {"domain": d}
    meta, body = fetch("https://" + d)
    r["https"] = meta is not None
    if meta is None:
        r["https_err"] = body
        meta, body = fetch("http://" + d)
        if meta is None:
            r["error"] = body
            return r
    code, final, t, size = meta.split()
    r.update(code=code, final=final, secs=float(t), kb=round(int(size) / 1024))
    low = body.lower()
    if "windows-1251" in low[:3000]:
        body = open(BODY, "rb").read().decode("cp1251", "replace"); low = body.lower()
    m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    r["title"] = re.sub(r"\s+", " ", m.group(1)).strip()[:110] if m else None
    r["viewport"] = "name=\"viewport\"" in low or "name='viewport'" in low or "name=viewport" in low
    g = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', body, re.I)
    plat = []
    for k, v in {"tilda": "Tilda", "wix.com": "Wix", "bitrix": "1C-Bitrix", "wp-content": "WordPress",
                 "taplink": "Taplink", "insales": "InSales", "shopify": "Shopify", "nethouse": "Nethouse",
                 "ucoz": "uCoz", "joomla": "Joomla", "opencart": "OpenCart", "mottor": "Mottor",
                 "lpmotor": "LPmotor", "flexbe": "Flexbe", "craftum": "Craftum", "webflow": "Webflow",
                 "readymag": "Readymag", "_next/": "Next.js", "modx": "MODX", "vigbo": "Vigbo",
                 "sellfy": "Sellfy", "ecwid": "Ecwid", "yclients": "YClients", "setup.ru": "Setup",
                 "umi.ru": "UMI", "netcat": "NetCat", "drupal": "Drupal", "mozello": "Mozello",
                 "creatium": "Creatium", "digitalocean": "DO"}.items():
        if k in low:
            plat.append(v)
    r["platform"] = (g.group(1)[:40] if g else None), plat
    yrs = re.findall(r"(?:©|&copy;|copyright)[^<]{0,40}?(20[0-2]\d)(?:\s*[-–—]\s*(20[0-2]\d))?", body, re.I)
    r["copyright"] = sorted({y for t in yrs for y in t if y})
    r["tables"] = low.count("<table")
    r["flash_or_frames"] = any(x in low for x in ("<frameset", ".swf", "<marquee", "<font "))
    r["cart"] = any(x in low for x in ("корзин", "add-to-cart", "addtocart", "t-store", "в корзину"))
    r["online_booking"] = any(x in low for x in ("yclients", "онлайн-запись", "записаться онлайн", "medflex", "prodoctorov", "napopravku", "dikidi", "бронирован", "travelline", "bnovo"))
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    r["text_chars"] = len(re.sub(r"\s+", " ", text))
    r["phones"] = sorted(set(re.findall(r"(?:\+7|8)[\s(\-]*\d{3}[\s)\-]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}", text)))[:4]
    r["emails"] = sorted(set(re.findall(r"[\w.\-]+@[\w\-]+\.[\w.\-]+", body)))[:4]
    r["social"] = sorted(set(re.findall(r"https?://(?:t\.me|vk\.com|vk\.ru|wa\.me|instagram\.com)/[\w.\-+/]+", body)))[:6]
    return r

for d in sys.argv[1:]:
    print(json.dumps(probe(d), ensure_ascii=False))
