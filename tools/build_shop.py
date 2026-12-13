#!/usr/bin/env python3
"""दूसरी दुकान वाला version बनाओ: index.html (मुख्य) से voice-rate-shop/ फ़ोल्डर।

चलाएँ: python3 tools/build_shop.py   (repo की जड़ से)
GitHub Action (.github/workflows/shop-edition.yml) main पर हर push के बाद यही चलाता है,
इसलिए index.html बदलते ही दुकान वाला version अपने आप उसी version पर आ जाता है।
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "voice-rate-shop")
ICONS = ["icon-192.png", "icon-512.png", "icon-maskable-512.png", "apple-touch-icon.png", "favicon-32.png"]


def must_replace(s, old, new, what):
    n = s.count(old)
    if n != 1:
        sys.exit("build_shop: '%s' %d बार मिला (1 चाहिए)" % (what, n))
    return s.replace(old, new)


def main():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    html = must_replace(html, '<html lang="hi" data-edition="own">', '<html lang="hi" data-edition="shop">', "edition flag")
    # Ankush Kirana का नाम पहली झलक में भी न दिखे (JS बाद में दुकान का नाम डालता है)
    html = re.sub(r"<title>[^<]*</title>", "<title>VOICE RATE</title>", html, count=1)
    html = must_replace(html, '<div class="s silverText" id="splashShop">ANKUSH KIRANA</div>',
                        '<div class="s silverText" id="splashShop"></div>', "splash name")
    html = must_replace(html, '<div class="sub silverText" id="hShop">ANKUSH KIRANA</div>',
                        '<div class="sub silverText" id="hShop"></div>', "header name")
    html = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="VOICE RATE — बोलकर रेट डालें और पूछें">', html, count=1)
    ver = re.search(r"const APP_VERSION = '([^']+)'", html).group(1)

    sw = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    sw = must_replace(sw, "const PFX = 'voice-rate-v';", "const PFX = 'voice-rate-shop-v';", "sw cache prefix")
    sw = sw.replace("// VOICE RATE service worker", "// VOICE RATE (दुकान वाला version) service worker", 1)

    man = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    man["name"] = "VOICE RATE"
    man["short_name"] = "Voice Rate"

    os.makedirs(OUT, exist_ok=True)
    note = "<!-- अपने आप बना है: tools/build_shop.py (index.html से)। यहाँ हाथ से न बदलें। -->\n"
    html = must_replace(html, "<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + note, "doctype")   # DOCTYPE सबसे ऊपर ही रहे
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)
    open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8").write(sw)
    open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8").write(json.dumps(man, ensure_ascii=False, indent=2) + "\n")
    for f in ICONS:
        shutil.copyfile(os.path.join(ROOT, f), os.path.join(OUT, f))
    print("voice-rate-shop/ बना —", ver)


if __name__ == "__main__":
    main()
