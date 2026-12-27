"""works.json から、X などに貼ったとき用のページ(w/<id>/)と絵(img/<id>-og.jpg)を作る。
使い方: python tools/build.py （絵も作り直すときは pip install pillow が要る。無ければ絵は飛ばす）"""
import html, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://saltums.github.io/"
try:
    from PIL import Image
except ImportError:
    Image = None

def og(w):
    out = R / f"img/{w['id']}-og.jpg"
    if Image is None:
        return
    im = Image.open(R / w["img"]).convert("RGB")
    if w["kind"] == "walk":
        h = round(im.width * 630 / 1200)
        y = round((im.height - h) * .3)
        card = im.crop((0, y, im.width, y + h)).resize((1200, 630), Image.LANCZOS)
    else:
        card = Image.new("RGB", (1200, 630), w["ground"])
        im = im.resize((round(550 * im.width / im.height), 550), Image.LANCZOS)
        card.paste(im, ((1200 - im.width) // 2, 40))
    card.save(out, quality=84)

for w in json.loads((R / "works.json").read_text(encoding="utf-8"))["works"]:
    if not w["show"]:   # 載せない作品: 前に配ったリンクは、名前も絵も出さずにトップへ送る
        old = R / "w" / w["id"] / "index.html"
        if old.exists():
            old.write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="robots" content="noindex"><title>sugarsaltmoonの保存庫</title><script>location.replace("../../")</script><a href="../../">sugarsaltmoonの保存庫</a></html>\n', encoding="utf-8", newline="\n")
        continue
    og(w)
    e = lambda s: html.escape(s, quote=True)
    url = f"{SITE}w/{w['id']}/"
    d = R / "w" / w["id"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(w['name'])}｜sugarsaltmoonの保存庫</title>
<meta name="description" content="{e(w['line'].replace(chr(10), '。') + '。')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="sugarsaltmoonの保存庫">
<meta property="og:title" content="{e(w['name'])}">
<meta property="og:description" content="{e(w['line'].replace(chr(10), '。') + '。')}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/{w['id']}-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script>location.replace("../../#{w['id']}")</script>
</head>
<body><a href="../../#{w['id']}">{e(w['name'])}</a></body>
</html>
""", encoding="utf-8", newline="\n")
    print("w/" + w["id"])
