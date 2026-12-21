"""Genera index.html a partir de menu.json.

Uso: python3 build.py
Los textos y precios viven en menu.json; este script solo los pinta.
"""

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
data = json.loads((ROOT / "menu.json").read_text(encoding="utf-8"))
r = data["restaurant"]
TAGS = r["tags"]


def money(n: int) -> str:
    return "₡" + f"{n:,}".replace(",", " ")


def e(s: str) -> str:
    return escape(s, quote=True)


def tags_html(tags):
    if not tags:
        return ""
    return "".join(
        f'<abbr class="tag tag-{t.lower()}" title="{e(TAGS[t])}">{t}</abbr>' for t in tags
    )


def prices_html(prices):
    rows = []
    for p in prices:
        label = f'<span class="p-label">{e(p["label"])}</span>' if p.get("label") else ""
        rows.append(
            f'<li class="price">{label}<span class="p-total">{money(p["total"])}</span>'
            f'<span class="p-base">{money(p["base"])} + imp.</span></li>'
        )
    cls = "prices multi" if len(prices) > 1 or prices[0].get("label") else "prices"
    return f'<ul class="{cls}">{"".join(rows)}</ul>'


def item_html(it):
    note = f'<p class="note">{e(it["note"])}</p>' if it.get("note") else ""
    desc = f'<p class="desc">{e(it["desc"])}</p>' if it.get("desc") else ""
    return (
        '<article class="item">'
        f'<header class="item-head"><h4>{e(it["name"])}</h4>{tags_html(it.get("tags"))}</header>'
        f"{note}{desc}{prices_html(it['prices'])}"
        "</article>"
    )


def list_html(rows, title=None):
    head = f"<h4 class=\"list-title\">{e(title)}</h4>" if title else ""
    lis = []
    for row in rows:
        note = f'<span class="note">{e(row["note"])}</span>' if row.get("note") else ""
        lis.append(
            f'<li><span class="l-name">{e(row["name"])}{note}</span>'
            f'<span class="l-dots" aria-hidden="true"></span>'
            f'<span class="l-price"><strong>{money(row["total"])}</strong>'
            f'<small>{money(row["base"])} + imp.</small></span></li>'
        )
    return f'<div class="list">{head}<ul>{"".join(lis)}</ul></div>'


def section_html(menu, s):
    parts = [f'<section class="section" id="{menu["id"]}-{s["id"]}" aria-labelledby="h-{menu["id"]}-{s["id"]}">']
    parts.append(f'<h3 class="section-title" id="h-{menu["id"]}-{s["id"]}">{e(s["title"])}</h3>')
    if s.get("lead"):
        parts.append(f'<p class="lead">{e(s["lead"])}</p>')
    if s.get("items"):
        parts.append('<div class="items">' + "".join(item_html(i) for i in s["items"]) + "</div>")
    for g in s.get("groups", []):
        parts.append(f'<div class="group"><h4 class="group-title">{e(g["title"])}</h4>')
        if g.get("items"):
            parts.append('<div class="items">' + "".join(item_html(i) for i in g["items"]) + "</div>")
        if g.get("list"):
            parts.append(list_html(g["list"]))
        parts.append("</div>")
    if s.get("extras"):
        parts.append(list_html(s["extras"]["rows"], s["extras"].get("title")))
    parts.append("</section>")
    return "".join(parts)


def menu_html(m):
    chips = "".join(
        f'<li><a href="#{m["id"]}-{s["id"]}">{e(s["title"])}</a></li>' for s in m["sections"]
    )
    intro = f'<p class="menu-intro">{e(m["intro"])}</p>' if m.get("intro") else ""
    subnav = (
        f'<nav class="subnav" aria-label="Secciones de {e(m["title"])}"><div class="scroll-shadow"><ul>{chips}</ul></div></nav>'
        if len(m["sections"]) > 1
        else ""
    )
    return (
        f'<section class="menu" id="{m["id"]}" aria-labelledby="h-{m["id"]}">'
        '<div class="menu-hero">'
        f'<div class="menu-hero-text"><p class="kicker">{e(m["subtitle"])}</p>'
        f'<h2 id="h-{m["id"]}">{e(m["title"])}</h2>{intro}</div>'
        f'<img src="{m["image"]}" alt="" loading="lazy" decoding="async" width="600" height="700">'
        "</div>"
        f"{subnav}"
        + "".join(section_html(m, s) for s in m["sections"])
        + "</section>"
    )


def story_html(st):
    paras = "".join(f"<p>{e(p)}</p>" for p in st["paragraphs"])
    return (
        '<section class="story" id="historia" aria-labelledby="h-historia">'
        f'<h2 id="h-historia">{e(st["title"])}</h2>'
        f'<div class="story-grid"><div class="story-text">{paras}'
        f'<p class="highlight">{e(st["highlight"])}</p></div>'
        f'<figure class="quote"><blockquote><p>“{e(st["quote"])}”</p></blockquote>'
        f'<figcaption><strong>{e(st["author"])}</strong><br>{e(st["role"])}</figcaption></figure></div>'
        "</section>"
    )


tabs = "".join(f'<li><a href="#{m["id"]}">{e(m["title"])}</a></li>' for m in data["menus"])
legend = "".join(
    f'<li>{tags_html([k])}<span>{e(v)}</span></li>' for k, v in TAGS.items()
)
cards = "".join(
    f'<li><a class="card" href="#{m["id"]}"><img src="{m["image"]}" alt="" width="600" height="700" decoding="async">'
    f'<span>{e(m["title"])}</span></a></li>'
    for m in data["menus"]
)
wa = f'https://wa.me/{r["whatsapp"].lstrip("+")}'
ig = f'https://instagram.com/{r["instagram"]}'

html = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Menú · {e(r["name"])} · {e(r["tagline"])}</title>
<meta name="description" content="Menú de {e(r["name"])}, pizza neonapolitana en {e(r["location"])}: pizzas, pastas, snacks de barra, café, cócteles, vinos y bebidas sin alcohol.">
<meta name="theme-color" content="#111111">
<meta property="og:title" content="Menú · {e(r["name"])}">
<meta property="og:description" content="{e(r["tagline"])}. Pizzas, pastas, snacks, café y bebidas.">
<meta property="og:type" content="website">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#contenido">Ir al menú</a>
<header class="topbar">
  <div class="topbar-inner">
    <a class="logo" href="#inicio" aria-label="{e(r["name"])}, inicio">400<sup>°</sup></a>
    <nav aria-label="Menús"><ul class="tabs">{tabs}</ul></nav>
  </div>
</header>
<main id="contenido">
  <section class="hero" id="inicio">
    <p class="hero-kicker">Pizza neonapolitana · {e(r["location"].split(",")[0])}</p>
    <h1><span class="hero-logo">400<sup>°</sup></span><span class="visually-hidden">{e(r["name"])}: menú</span></h1>
    <p class="hero-tagline">{e(r["tagline"])}</p>
    <ul class="cards">{cards}</ul>
    <div class="legend"><p>Nuestra nomenclatura</p><ul>{legend}</ul></div>
  </section>
  {"".join(menu_html(m) for m in data["menus"])}
  {story_html(data["story"])}
</main>
<footer class="footer">
  <p class="footer-logo">400<sup>°</sup></p>
  <p class="footer-tag">{e(r["tagline"])}</p>
  <ul class="contact">
    <li><a class="btn" href="{wa}" rel="noopener">WhatsApp {e(r["whatsappLabel"])}</a></li>
    <li><a class="btn btn-ghost" href="{ig}" rel="noopener">Instagram @{e(r["instagram"])}</a></li>
    <li><a class="btn btn-ghost" href="mailto:{e(r["email"])}">{e(r["email"])}</a></li>
  </ul>
  <p class="footer-place">{e(r["location"])}</p>
  <p class="tax">*{e(r["taxNote"])}</p>
  <p class="thanks">Si te gustó, ¡regalanos un like y seguinos en redes! Si no te gustó, ¡regalanos tu feedback para mejorar!</p>
</footer>
<script src="nav.js" defer></script>
</body>
</html>
"""

(ROOT / "index.html").write_text(html, encoding="utf-8")
print("index.html", len(html), "bytes")
