"""Wartungsseite für herzweg24.de bis zum Livegang.

Erzeugt eine einzelne, komplett eigenständige HTML-Datei (wartung/index.html):
Schriften, Icons, Logo und Teamfoto sind eingebettet, es werden keine externen
Dienste geladen (keine Cookies, kein Tracking). Aufruf: python3 tools/build_wartung.py
"""
import base64, io, subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "wartung" / "index.html"

def b64(data): return base64.b64encode(data).decode()

def font(weight):
    return b64((ROOT / f"assets/fonts/figtree-latin-{weight}-normal.woff2").read_bytes())

# Phosphor-Icons: nur die benötigten Glyphen einbetten
ICONS = {"phone": 0xE3B8, "whatsapp-logo": 0xE5D0, "envelope-simple": 0xE218, "clock": 0xE19A,
         "arrow-right": 0xE06C, "calendar-check": 0xE712, "hand-heart": 0xE810, "house": 0xE2C2}
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "ph.woff2"
    subprocess.run(["pyftsubset", str(ROOT / "assets/icons/Phosphor.woff2"),
                    "--unicodes=" + ",".join(f"U+{c:04X}" for c in ICONS.values()),
                    "--flavor=woff2", f"--output-file={out}"], check=True)
    ph = b64(out.read_bytes())

def jpg(path, w, q=78):
    im = Image.open(path).convert("RGB"); im.thumbnail((w, w * 2))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    return b64(buf.getvalue()), im.size

def png(path, w):
    im = Image.open(path); im.thumbnail((w, w))
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return b64(buf.getvalue())

team, (tw, th) = jpg(ROOT / "assets/img/team-gruppe.jpg", 1100)
logo = png(ROOT / "assets/img/logo-herzweg24-360.png", 220)

icon_css = "".join(f'.ph-{n}:before{{content:"\\{c:x}"}}' for n, c in ICONS.items())

HTML = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Herzweg24 | Unsere neue Website ist bald da</title>
<meta name="description" content="Betreuungsdienst Herzweg24 aus Ammerthal: 24-Stunden-Betreuung, Kurzzeitbetreuung und Alltagsbegleitung in der Oberpfalz. Unsere neue Website ist bald online, wir sind wie gewohnt für Sie erreichbar.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#8e3f40">
<style>
@font-face {{ font-family: "Figtree"; src: url(data:font/woff2;base64,{font(400)}) format("woff2"); font-weight: 400; font-display: swap; }}
@font-face {{ font-family: "Figtree"; src: url(data:font/woff2;base64,{font(600)}) format("woff2"); font-weight: 600; font-display: swap; }}
@font-face {{ font-family: "Figtree"; src: url(data:font/woff2;base64,{font(700)}) format("woff2"); font-weight: 700; font-display: swap; }}
@font-face {{ font-family: "Phosphor"; src: url(data:font/woff2;base64,{ph}) format("woff2"); font-display: block; }}
.ph {{ font-family: "Phosphor" !important; font-style: normal; font-weight: normal; line-height: 1; display: inline-block; -webkit-font-smoothing: antialiased; }}
{icon_css}
:root {{
  --red: #ac5454; --red-dark: #8e3f40; --cream: #f2e8dc; --ink: #241f1e; --ink-soft: #5d5653;
  --line: #e6dccf; --bg: #fdfbf8; --radius: 14px; --ease-out: cubic-bezier(.16, 1, .3, 1);
}}
*, *::before, *::after {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; min-height: 100dvh; display: flex; flex-direction: column; background: var(--bg); color: var(--ink); font-family: "Figtree", system-ui, sans-serif; font-size: 1.0625rem; line-height: 1.6; -webkit-font-smoothing: antialiased; }}
::selection {{ background: var(--red); color: #fff; }}
a {{ color: inherit; }}
:focus-visible {{ outline: 2px solid var(--red); outline-offset: 3px; border-radius: 4px; }}
.wrap {{ width: min(1180px, 100% - 2.5rem); margin-inline: auto; }}

main {{ flex: 1; display: grid; align-items: center; padding-block: clamp(2rem, 1rem + 4vw, 4.5rem); }}
.grid {{ display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: clamp(2rem, 5vw, 5rem); align-items: center; }}
.logo {{ display: block; width: 92px; height: 92px; border-radius: 999px; background: #fff; box-shadow: 0 10px 30px -14px rgb(122 53 54 / .45); }}
h1 {{ font-size: clamp(2.3rem, 1.5rem + 3.2vw, 3.9rem); line-height: 1.06; letter-spacing: -.03em; font-weight: 700; margin: 1.75rem 0 0; text-wrap: balance; }}
h1 .accent {{ color: var(--red-dark); }}
.lead {{ font-size: clamp(1.1rem, 1rem + .4vw, 1.3rem); color: var(--ink-soft); margin: 1.1rem 0 0; max-width: 34rem; text-wrap: pretty; }}
.services {{ list-style: none; margin: 1.75rem 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: .5rem; }}
.services li {{ display: inline-flex; align-items: center; gap: .45rem; padding: .45rem .9rem; border-radius: 999px; background: var(--cream); font-weight: 600; font-size: .98rem; }}
.services .ph {{ color: var(--red); font-size: 1.05rem; }}
.services .new {{ font-size: .78rem; font-weight: 700; color: #fff; background: var(--red-dark); padding: .12rem .45rem; border-radius: 999px; }}

.actions {{ display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 2.25rem; }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: .55rem; min-height: 3.4rem; padding: .8rem 1.5rem; border-radius: 999px; font-weight: 600; font-size: 1.05rem; text-decoration: none; transition: transform 160ms var(--ease-out), background-color 160ms var(--ease-out), box-shadow 200ms var(--ease-out); white-space: nowrap; }}
.btn .ph {{ font-size: 1.2rem; }}
.btn-primary {{ background: var(--red-dark); color: #fff; box-shadow: 0 12px 26px -14px rgb(122 53 54 / .7); }}
.btn-ghost {{ background: #fff; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--line); }}
@media (hover: hover) and (pointer: fine) {{
  .btn-primary:hover {{ background: #7a3536; }}
  .btn-ghost:hover {{ box-shadow: inset 0 0 0 1.5px var(--red); }}
}}
.btn:active {{ transform: translateY(1px) scale(.99); }}
.btn .num {{ font-variant-numeric: tabular-nums; }}

.reach {{ margin-top: 2rem; display: grid; gap: .55rem; color: var(--ink-soft); font-size: 1rem; }}
.reach p {{ margin: 0; display: flex; gap: .6rem; align-items: baseline; }}
.reach .ph {{ color: var(--red); font-size: 1.1rem; transform: translateY(.15em); }}
.reach a {{ color: var(--ink); font-weight: 600; text-underline-offset: .2em; text-decoration-color: var(--line); }}
.reach a:hover {{ text-decoration-color: var(--red); }}

figure {{ margin: 0; position: relative; }}
figure img {{ display: block; width: 100%; height: auto; aspect-ratio: {tw} / {th}; object-fit: cover; border-radius: calc(var(--radius) * 1.6); box-shadow: 0 40px 80px -48px rgb(122 53 54 / .55); }}
figcaption {{ position: absolute; left: 1.1rem; bottom: -1.4rem; display: grid; gap: .05rem; padding: .85rem 1.15rem; background: #fff; border-radius: var(--radius); box-shadow: 0 18px 40px -22px rgb(122 53 54 / .5); line-height: 1.35; }}
figcaption strong {{ font-size: 1rem; }}
figcaption span {{ font-size: .92rem; color: var(--ink-soft); }}

footer {{ border-top: 1px solid var(--line); padding: 1.25rem 0; font-size: .92rem; color: var(--ink-soft); }}
footer .wrap {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: .5rem 1.5rem; }}
footer nav {{ display: flex; gap: 1.25rem; }}
footer a {{ text-underline-offset: .2em; }}

.rise {{ animation: rise 700ms var(--ease-out) both; }}
.rise:nth-child(2) {{ animation-delay: 60ms; }} .rise:nth-child(3) {{ animation-delay: 120ms; }}
.rise:nth-child(4) {{ animation-delay: 180ms; }} .rise:nth-child(5) {{ animation-delay: 240ms; }} .rise:nth-child(6) {{ animation-delay: 300ms; }}
figure.rise {{ animation-delay: 150ms; }}
@keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} }}
@media (prefers-reduced-motion: reduce) {{ .rise {{ animation: none; }} .btn {{ transition: none; }} }}

@media (max-width: 900px) {{
  .grid {{ grid-template-columns: 1fr; }}
  .grid {{ gap: 0; }}
  .copy {{ display: contents; }}
  .logo {{ order: -2; width: 72px; height: 72px; margin-bottom: 1.25rem; }}
  figure {{ order: -1; margin-bottom: 2.75rem; }}
  h1 {{ margin-top: 0; }}
}}
@media (max-width: 520px) {{
  .actions .btn {{ width: 100%; }}
  figcaption {{ left: .75rem; right: .75rem; }}
}}
</style>
</head>
<body>
<main>
  <div class="wrap grid">
    <div class="copy">
      <img class="logo rise" src="data:image/png;base64,{logo}" width="92" height="92" alt="Betreuungsdienst Herzweg24">
      <h1 class="rise">Unsere neue Website <span class="accent">ist bald da.</span></h1>
      <p class="lead rise">Bis dahin sind wir wie gewohnt persönlich für Sie da. Rufen Sie uns an oder schreiben Sie uns, die Beratung ist kostenlos und unverbindlich.</p>
      <ul class="services rise" aria-label="Unsere Leistungen">
        <li><i class="ph ph-house" aria-hidden="true"></i>24-Stunden-Betreuung</li>
        <li><i class="ph ph-calendar-check" aria-hidden="true"></i>Kurzzeitbetreuung zuhause <span class="new">Neu</span></li>
        <li><i class="ph ph-hand-heart" aria-hidden="true"></i>Alltagsbegleitung</li>
      </ul>
      <div class="actions rise">
        <a class="btn btn-primary" href="tel:+4996287409897"><i class="ph ph-phone" aria-hidden="true"></i><span class="num">09628 7409897</span></a>
        <a class="btn btn-ghost" href="https://wa.me/491705248684" target="_blank" rel="noopener"><i class="ph ph-whatsapp-logo" aria-hidden="true"></i>WhatsApp</a>
      </div>
      <div class="reach rise">
        <p><i class="ph ph-clock" aria-hidden="true"></i><span>Erreichbar Mo bis Do 9 bis 18 Uhr, Fr und Sa 9 bis 12 Uhr</span></p>
        <p><i class="ph ph-envelope-simple" aria-hidden="true"></i><span>Oder per E-Mail an <a href="mailto:info@herzweg24.de">info@herzweg24.de</a></span></p>
      </div>
    </div>
    <figure class="rise">
      <img src="data:image/jpeg;base64,{team}" width="{tw}" height="{th}" alt="Alexandra, Elena und Ralf Fanderl von Herzweg24">
      <figcaption><strong>Alexandra, Elena und Ralf Fanderl</strong><span>Ihr Familienbetrieb aus Ammerthal</span></figcaption>
    </figure>
  </div>
</main>
<footer>
  <div class="wrap">
    <span>© 2026 Betreuungsdienst Herzweg24 GbR</span>
    <nav aria-label="Rechtliches"><a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a></nav>
  </div>
</footer>
</body>
</html>
"""

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(HTML, encoding="utf-8")
print("ok", OUT, round(len(HTML) / 1024), "KB")
