"""Делает из готовых страниц сайта код для Тильды (dumpgallery.kz/edu).

Каждая страница /edu на Тильде — один блок T123 «HTML-код». Запуск после build.py:
    python3 tools/build.py . && python3 tools/tilda.py .
Код появится в tilda/. Что изменилось в git diff по tilda/, то и вставить на Тильде целиком.
Картинки Тильда берёт с dump.timnosov.com, поэтому сначала публикуется этот сайт.
"""
import os, re, sys

os.chdir(sys.argv[1])
IMG = "https://dump.timnosov.com/img/"
# страница здесь -> номер страницы в редакторе Тильды: https://tilda.kz/page/?pageid=НОМЕР
PAGES = {
    "index": 497693003, "manifest": 497687403, "works": 497746703, "lectors": 498485403,
    "about": 498487303, "contemporary-kz": 498490303, "curator1": 498492503, "curator2": 498502403,
    "fundraising": 498505903, "history-region": 498508603, "komiks": 498511903, "komiks-2": 498515003,
    "kompoziciya": 498516503, "opencalls": 498520403, "p5js": 498521903, "pismo": 498526203,
    "ritmy-i-patterny": 498533403, "samizdat": 498538603, "strategy": 498541303,
    "td-course": 498543803, "telo-teatra": 498550603, "community-day": 506148203,
    "vyshivka": 515362303, "muzykalnyy-menedzhment": 515366503, "idiolect": 515368803,
    "chitatelskiy-vorkshop": 517461903,
}
CSS = open("tools/tilda.css").read().strip()
MENU_SCRIPT = open("tools/menu.js").read().strip()
# только для /edu: ссылки вида /edu#soon на Тильде без этого не докручивают до раздела
INDEX_SCRIPT = open("tools/tilda-index.js").read().strip()


def for_tilda(html):
    html = html.replace('src="img/', f'src="{IMG}')
    html = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: f'href="/edu{m[1] or ""}"', html)
    return re.sub(r'href="([\w-]+)\.html"', r'href="/edu/\1"', html)


os.makedirs("tilda", exist_ok=True)
for name in PAGES:
    src = open(f"{name}.html").read()
    nav = re.search(r"<nav>.*?</nav>", src, re.S)[0]
    main = re.search(r"<main.*</main>", src, re.S)[0]
    nav = nav.replace("</nav>", '  <a class="back" href="https://dumpgallery.kz/">dump gallery</a>\n</nav>')
    with open(f"tilda/{name}.html", "w") as f:
        f.write(f'<style>\n{CSS}\n</style>\n<div class="de">\n{for_tilda(nav)}\n{for_tilda(main)}\n</div>\n<script>\n{MENU_SCRIPT}\n</script>\n')
        if name == "index":
            f.write(f"<script>\n{INDEX_SCRIPT}\n</script>\n")

missing = {f[:-5] for f in os.listdir(".") if f.endswith(".html")} - set(PAGES)
if missing:
    print("Нет страницы на Тильде, создать и вписать номер в PAGES:", ", ".join(sorted(missing)))
