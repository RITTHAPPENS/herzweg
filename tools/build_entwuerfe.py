"""Erzeugt die drei Startseiten-Entwürfe (entwurf-a/b/c.html) aus gemeinsamen Inhalten."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Früher Microsoft Forms, jetzt eigenes Formular auf der Kontaktseite (Tracking über dataLayer)
FORM = "kontakt.html#anfrage"
TEL = "tel:+4996287409897"
WA = "https://wa.me/491705248684"

def btn_call(cls="btn-primary"):
    return f'<a class="btn {cls}" href="{TEL}" data-conversion="anruf"><i class="ph ph-phone" aria-hidden="true"></i>Jetzt anrufen</a>'

def btn_form(cls="btn-ghost"):
    return f'<a class="btn {cls}" href="{FORM}" data-conversion="formular">Rückruf anfordern</a>'

def img(name, alt, w, h, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else ('decoding="async"' if eager is None else 'loading="lazy"')
    return f'<img src="assets/img/{name}.jpg" width="{w}" height="{h}" alt="{alt}" {load} class="{cls}">'

HEAD = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>24 Stunden Pflege Amberg &amp; Oberpfalz | Herzweg24</title>
<meta name="description" content="Liebevolle 24-Stunden-Betreuung für Ihre Angehörigen in den eigenen vier Wänden. Persönliche Beratung vor Ort im Raum Amberg. Jetzt kostenlos anfragen.">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/img/logo-herzweg24.png">
<link rel="stylesheet" href="assets/icons/icons.css">
<link rel="stylesheet" href="assets/css/base.css">
<script>document.documentElement.classList.add('js')</script>
<style>{css}</style>
</head>
<body class="{body}">
<a class="sr-only" href="#inhalt">Zum Inhalt springen</a>
"""

BRAND = """<a class="brand" href="#top" aria-label="Betreuungsdienst Herzweg24, zur Startseite">
  <img src="assets/img/logo-herzweg24-360.png" width="180" height="180" alt="Betreuungsdienst Herzweg24">
</a>"""

HEADER = f"""<header class="site-header" id="top">
  <div class="wrap header-inner">
    {BRAND}
    <nav class="main-nav" id="nav" aria-label="Hauptnavigation">
      <a href="#leistungen"><span>Leistungen</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a><a href="#kosten"><span>Kosten</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a><a href="#betreuungskraefte"><span>Betreuungskräfte</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a><a href="#ueber-uns"><span>Über uns</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a><a href="#kontakt" class="nav-mobile-only"><span>Kontakt</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a>
      <div class="nav-extra">
        <a class="btn btn-primary" href="{TEL}" data-conversion="anruf"><i class="ph ph-phone" aria-hidden="true"></i>09628 7409897</a>
        <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener" data-conversion="whatsapp"><i class="ph ph-whatsapp-logo" aria-hidden="true"></i>Per WhatsApp schreiben</a>
        <p><i class="ph ph-clock" aria-hidden="true"></i>Mo bis Do 9 bis 18, Fr und Sa 9 bis 12 Uhr</p>
      </div>
    </nav>
    <a class="header-phone" href="{TEL}" data-conversion="anruf"><i class="ph ph-phone" aria-hidden="true"></i>09628 7409897</a>
    <a class="btn btn-primary header-cta" href="{FORM}" data-conversion="formular">Rückruf anfordern</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menü öffnen"><i class="ph ph-list" aria-hidden="true"></i></button>
  </div>
</header>
<main id="inhalt">
"""

H1 = '24-Stunden-Pflege zuhause in <span class="accent">Amberg und der Oberpfalz</span>'
SUB = "Wir vermitteln Betreuungskräfte, die bei Ihren Angehörigen einziehen. Persönlich begleitet von uns, einer Familie aus Ammerthal."
FACTS = [("Familienbetrieb aus Ammerthal", "Elena, Alexandra und Ralf Fanderl"),
         ("Beratung bei Ihnen zuhause", "im Umkreis von ca. 50 km um Amberg"),
         ("In 5 bis 10 Tagen vor Ort", "oder zu Ihrem Wunschtermin")]
SITUATIONS = [("Nach dem Krankenhaus", "Die Entlassung steht bevor, aber allein klappt der Alltag noch nicht."),
              ("Bei Demenz", "Ihre Mutter oder Ihr Vater braucht Orientierung und jemanden, der rund um die Uhr da ist."),
              ("Wenn Ihre Kraft nicht mehr reicht", "Sie pflegen selbst und merken, dass es so nicht weitergehen kann.")]
ALLTAG = ["Haushalt und Wäsche", "Mahlzeiten zubereiten", "Einkäufe und Besorgungen", "Spaziergänge und Begleitung", "Eine feste Tagesstruktur"]
BETREUUNG = ["Grundpflege, z. B. Waschen und Anziehen", "Hilfe beim Toilettengang", "Betreuung bei Demenz", "Auch bei höherem Pflegegrad", "Gesellschaft und Gespräche"]
STEPS = [("Sie rufen uns an", "Erzählen Sie uns kurz, worum es geht. Kostenlos und unverbindlich."),
         ("Wir kommen zu Ihnen nach Hause", "Wir lernen Ihre Angehörigen kennen und besprechen in Ruhe, was gebraucht wird."),
         ("Die Betreuungskraft zieht ein", "In 5 bis 10 Tagen oder zu Ihrem Wunschtermin. Wir bleiben die ganze Zeit Ihr Ansprechpartner.")]
QUESTIONS = [("Ist das legal?", "Ja. Unsere Betreuungskräfte kommen überwiegend aus Polen und arbeiten über feste Partneragenturen mit A1-Bescheinigung. Sie sind in ihrem Heimatland sozialversichert."),
             ("Spricht die Betreuungskraft Deutsch?", "Ihre Wünsche zu Deutschkenntnissen, Führerschein oder Nichtraucher berücksichtigen wir bei der Auswahl."),
             ("Und wenn es menschlich nicht passt?", "Dann tauschen wir die Betreuungskraft auf Ihren Wunsch zeitnah aus.")]
FAQ = [("Was bedeutet 24-Stunden-Pflege genau?", "Eine Betreuungskraft wohnt mit im Haushalt Ihres Angehörigen und unterstützt im Alltag und bei der Grundpflege. Sie hat geregelte Pausen und Freizeit, ist aber im Haus und damit da, wenn sie gebraucht wird."),
       ("Wie schnell kann eine Betreuungskraft bei uns sein?", "In der Regel innerhalb von 5 bis 10 Tagen nach dem Beratungsgespräch. Wenn Sie einen festen Starttermin brauchen, zum Beispiel die Entlassung aus dem Krankenhaus, planen wir darauf hin."),
       ("Was müssen wir zuhause bereitstellen?", "Ein eigenes Zimmer für die Betreuungskraft, einen Internetzugang sowie die Mitbenutzung von Bad und Küche."),
       ("Wie oft wechselt die Betreuungskraft?", "Üblich ist ein Wechsel alle 2 bis 3 Monate. Wir begleiten jeden Wechsel persönlich."),
       ("Übernimmt die Betreuungskraft auch Pflege?", "Ja, die Grundpflege wie Waschen, Anziehen und Hilfe beim Toilettengang. Medizinische Behandlungspflege wie Spritzen oder Wundversorgung übernimmt ein ambulanter Pflegedienst."),
       ("Wo beraten Sie vor Ort?", "Im Umkreis von etwa 50 km um Amberg, zum Beispiel in Sulzbach-Rosenberg, Schwandorf, Neumarkt und Weiden. Außerhalb davon vermitteln wir ebenfalls und beraten Sie telefonisch.")]
PEOPLE = [("Alexandra Fanderl", "über 8 Jahre in der Pflege", "team-alexandra"), ("Elena Fanderl", "Sozialpädagogin", "team-elena"), ("Ralf Fanderl", "Organisation und Verwaltung", "team-ralf")]
PLACES = "Amberg, Ammerthal, Sulzbach-Rosenberg, Hirschau, Schwandorf, Burglengenfeld, Nabburg, Neumarkt i. d. OPf., Weiden i. d. OPf., Auerbach i. d. OPf. und Hersbruck"

def checks(items):
    return '<ul class="check-list">' + "".join(f'<li><i class="ph ph-check" aria-hidden="true"></i>{t}</li>' for t in items) + "</ul>"

def faq_block():
    return '<div class="faq-list">' + "".join(
        f'<details><summary>{q}<i class="ph ph-caret-down" aria-hidden="true"></i></summary><p class="answer">{a}</p></details>' for q, a in FAQ) + "</div>"

def people_block():
    return '<div class="people">' + "".join(
        f'<figure class="r"><div class="photo">{img(f, n, 960, 1200, eager=None)}</div><figcaption><strong>{n}</strong><span>{r}</span></figcaption></figure>' for n, r, f in PEOPLE) + "</div>"

FOOTER = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>{BRAND}<p>Betreuungsdienst Herzweg24 GbR<br>Familienbetrieb aus Ammerthal</p></div>
      <div><h3>Kontakt</h3><ul><li><a href="{TEL}" data-conversion="anruf">09628 7409897</a></li><li><a href="tel:+491705248684" data-conversion="anruf">0170 5248684</a></li><li><a href="mailto:info@herzweg24.de">info@herzweg24.de</a></li><li><a class="social" href="https://www.instagram.com/herzweg24" target="_blank" rel="noopener" aria-label="Herzweg24 auf Instagram (neuer Tab)"><i class="ph ph-instagram-logo" aria-hidden="true"></i>Instagram</a></li></ul></div>
      <div><h3>Seiten</h3><ul><li><a href="#leistungen">Leistungen</a></li><li><a href="#kosten">Kosten</a></li><li><a href="#betreuungskraefte">Betreuungskräfte</a></li><li><a href="#ueber-uns">Über uns</a></li><li><a href="#kontakt">Kontakt</a></li></ul></div>
    </div>
    <div class="footer-bottom"><span>© 2026 Betreuungsdienst Herzweg24 GbR</span><span><a href="#">Impressum</a><a href="#">Datenschutz</a></span></div>
  </div>
</footer>
<nav class="mobile-bar" aria-label="Schnellkontakt">
  <a class="call" href="{TEL}" data-conversion="anruf"><i class="ph ph-phone" aria-hidden="true"></i>Anrufen</a>
  <a href="{WA}" target="_blank" rel="noopener" data-conversion="whatsapp"><i class="ph ph-whatsapp-logo" aria-hidden="true"></i>WhatsApp</a>
  <a href="{FORM}" data-conversion="formular"><i class="ph ph-chat-circle-text" aria-hidden="true"></i>Rückruf</a>
</nav>
<script>
(function () {{
  var header = document.querySelector('.site-header'), toggle = document.querySelector('.menu-toggle'), nav = document.getElementById('nav');
  function setOpen(o) {{ header.classList.toggle('open', o); document.documentElement.classList.toggle('menu-open', o); toggle.setAttribute('aria-expanded', o); toggle.setAttribute('aria-label', o ? 'Menü schließen' : 'Menü öffnen'); toggle.firstElementChild.className = 'ph ' + (o ? 'ph-x' : 'ph-list'); }}
  var sen = document.createElement('div'); sen.style.cssText = 'position:absolute;top:0;left:0;width:1px;height:48px;pointer-events:none'; document.body.prepend(sen);
  new IntersectionObserver(function (e) {{ header.classList.toggle('scrolled', !e[0].isIntersecting); }}).observe(sen);
  toggle.addEventListener('click', function () {{ setOpen(!header.classList.contains('open')); }});
  nav.addEventListener('click', function (e) {{ if (e.target.closest('a')) setOpen(false); }});
  document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && header.classList.contains('open')) {{ setOpen(false); toggle.focus(); }} }});
  document.addEventListener('click', function (e) {{ if (header.classList.contains('open') && !header.contains(e.target)) setOpen(false); }});
  // Hero: gestaffelt beim Laden. Restliche Inhalte: einmal beim Hineinscrollen, Staffelung innerhalb einer Gruppe.
  var hero = document.querySelectorAll('.hero .rise');
  hero.forEach(function (el, i) {{ el.style.setProperty('--i', i); }});
  requestAnimationFrame(function () {{ requestAnimationFrame(function () {{ hero.forEach(function (el) {{ el.classList.add('in'); }}); }}); }});
  document.querySelectorAll('[data-group]').forEach(function (g) {{ g.querySelectorAll('.r').forEach(function (el, i) {{ el.classList.add('rise'); el.style.setProperty('--i', i); }}); }});
  var items = document.querySelectorAll('main .rise:not(.hero .rise)');
  if (!('IntersectionObserver' in window)) {{ items.forEach(function (el) {{ el.classList.add('in'); }}); return; }}
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}); }}, {{ rootMargin: '0px 0px -10% 0px', threshold: 0.12 }});
  items.forEach(function (el) {{ io.observe(el); }});
}})();
</script>
</body>
</html>
"""

def contact_block(dark=False):
    c1 = btn_call("btn-light" if dark else "btn-primary")
    wa_cls = "btn-outline-light" if dark else "btn-ghost"
    return f"""<div class="contact-inner" data-group>
  <div class="r">
    <h2>Sprechen wir über Ihre Situation</h2>
    <p class="lead">Kostenlos und unverbindlich. Wir hören zu und sagen Ihnen ehrlich, was möglich ist.</p>
    <a class="contact-phone" href="{TEL}" data-conversion="anruf">09628 7409897</a>
    <p class="contact-meta">Mobil: <a href="tel:+491705248684" data-conversion="anruf">0170 5248684</a><br>Mo bis Do 9 bis 18 Uhr, Fr und Sa 9 bis 12 Uhr</p>
  </div>
  <div class="contact-actions r">
    {c1}
    <a class="btn {wa_cls}" href="{WA}" target="_blank" rel="noopener" data-conversion="whatsapp"><i class="ph ph-whatsapp-logo" aria-hidden="true"></i>Per WhatsApp schreiben</a>
    {btn_form(wa_cls)}
  </div>
</div>"""

def page(css, body, html_main):
    return HEAD.format(css=css, body=body) + HEADER + html_main + FOOTER

# ---------------------------------------------------------------- Entwurf A
A_CSS = """
:root { --font: "Figtree", system-ui, sans-serif; --bg: #fdfbf8; }
.hero { background: var(--cream); overflow: hidden; }
.hero-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); min-height: min(720px, calc(100dvh - 5.5rem)); }
.hero-copy { align-self: center; padding: clamp(3rem, 6vw, 5rem) clamp(1.25rem, 5vw, 4.5rem) clamp(3rem, 6vw, 5rem) max(1.25rem, calc((100vw - 1200px) / 2)); }
.hero-copy h1 { max-width: 17ch; font-size: clamp(2.2rem, 1.4rem + 2.4vw, 3.4rem); }
.hero-copy .lead { margin-top: 1.4rem; max-width: 40ch; color: #4f4744; }
.hero-actions { display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 2.2rem; }
.hero-media { position: relative; }
.hero-media img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 40%; border-bottom-left-radius: 48px; }
.facts { background: var(--cream); padding-block: clamp(2.5rem, 4vw, 3.5rem) clamp(3rem, 5vw, 4.5rem); }
.facts ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
.facts li { background: #fff; border-radius: var(--radius); padding: 1.4rem 1.5rem; display: grid; grid-template-columns: auto 1fr; gap: .2rem 1rem; box-shadow: 0 10px 30px -22px rgb(122 53 54 / .45); }
.facts .ph { grid-row: span 2; font-size: 1.8rem; color: var(--red); }
.facts strong { font-weight: 600; font-size: 1.1rem; }
.facts span { color: var(--ink-soft); font-size: 1rem; }
.sit-grid { display: grid; grid-template-columns: 1.15fr 1fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
.sit-photos { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: auto auto; gap: 1rem; }
.sit-photos .photo:first-child { grid-column: 1 / -1; aspect-ratio: 16 / 10; }
.sit-photos .photo { aspect-ratio: 1; }
.sit-list { margin-top: 2rem; display: grid; gap: 1.5rem; }
.sit-list h3 { margin-bottom: .25rem; }
.sit-list p { color: var(--ink-soft); }
.services { background: var(--cream); }
.services-head { max-width: 46rem; }
.services-head .lead { margin-top: 1rem; }
.services-grid { margin-top: 2.75rem; display: grid; grid-template-columns: 1fr 1fr 1.1fr; gap: 1.25rem; align-items: stretch; }
.svc { background: #fff; border-radius: var(--radius); padding: 1.9rem; }
.svc h3 { margin-bottom: 1.1rem; }
.svc-short { background: var(--red); color: #fff; border-radius: var(--radius); padding: 1.9rem; display: flex; flex-direction: column; }
.svc-short h3 { color: #fff; font-size: 1.5rem; margin-bottom: .6rem; }
.svc-short p { color: rgb(255 255 255 / .9); margin-bottom: 1.2rem; }
.svc-short .check-list .ph { color: #fff; }
.svc-short .btn { margin-top: auto; align-self: flex-start; }
.svc-note { margin-top: 1.5rem; color: var(--ink-soft); font-size: 1rem; }
.steps-head { text-align: center; max-width: 40rem; margin-inline: auto; }
.steps-head .lead { margin: 1rem auto 0; }
.steps { list-style: none; margin: 3.5rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.5rem; counter-reset: s; position: relative; }
.steps::before { content: ""; position: absolute; top: 1.5rem; left: 16%; right: 16%; height: 2px; background: var(--line); }
.steps li { counter-increment: s; text-align: center; position: relative; }
.steps li::before { content: counter(s); display: grid; place-items: center; width: 3rem; height: 3rem; margin: 0 auto 1.2rem; border-radius: 50%; background: var(--red); color: #fff; font-weight: 700; box-shadow: 0 0 0 8px var(--bg); }
.steps h3 { margin-bottom: .4rem; }
.steps p { color: var(--ink-soft); max-width: 30ch; margin-inline: auto; }
.steps-cta { text-align: center; margin-top: 3rem; }
.qa-grid { display: grid; grid-template-columns: .9fr 1.1fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
.qa-grid .photo { aspect-ratio: 4 / 5; }
.qa-grid .photo img { object-position: 58% 40%; }
.qa { margin-top: 2rem; display: grid; gap: 1.6rem; }
.qa dt { font-weight: 600; font-size: 1.2rem; }
.qa dd { margin: .3rem 0 0; color: var(--ink-soft); }
.team { background: var(--cream); }
.team-grid { display: grid; grid-template-columns: 1fr 1.15fr; gap: clamp(2rem, 5vw, 5rem); align-items: start; }
.team-grid p + p { margin-top: 1rem; }
.team-grid .lead { margin: 1rem 0 1.25rem; }
.team-photo { margin: 0; }
.team-photo .photo { aspect-ratio: 4 / 3; }
.team-photo .photo img { object-position: 50% 30%; }
.team-photo figcaption { margin-top: .8rem; color: var(--ink-soft); font-size: 1rem; }
.people figcaption { margin-top: .75rem; }
.people strong { display: block; font-weight: 600; }
.people span { color: var(--ink-soft); font-size: .95rem; }
.costs-grid { display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 5rem); }
.costs-grid .lead { margin-top: 1rem; }
.hint { margin-top: 1.5rem; padding: 1.2rem 1.4rem; background: var(--cream); border-radius: var(--radius); color: var(--ink-soft); font-size: 1.02rem; }
.hint strong { color: var(--ink); }
.factors h3 { margin-bottom: 1rem; }
.factors a { display: inline-block; margin-top: 1.3rem; font-weight: 600; }
.area { padding-top: 0; }
#kosten { padding-bottom: clamp(3rem, 5vw, 4.5rem); }
.area-box { border-top: 1px solid var(--line); padding-top: clamp(3rem, 5vw, 4.5rem); display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 5vw, 5rem); }
.area-box .lead { margin-top: 1rem; }
.area-box .places { color: var(--ink-soft); }
.area-box .places strong { color: var(--ink); }
.faq { background: var(--cream); }
.faq-grid { display: grid; grid-template-columns: .8fr 1.2fr; gap: clamp(2rem, 5vw, 5rem); }
.faq-grid .lead { margin-top: 1rem; }
.faq .faq-list details { border-color: rgb(36 31 30 / .12); }
.contact { background: var(--red); color: #fff; }
.contact-inner { display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
.contact h2 { color: #fff; }
.contact .lead { color: rgb(255 255 255 / .9); margin-top: 1rem; }
.contact-phone { display: inline-block; margin-top: 1.6rem; font-size: clamp(2rem, 1.4rem + 2vw, 3rem); font-weight: 700; color: #fff; text-decoration: none; letter-spacing: -.01em; }
.contact-meta { margin-top: .5rem; color: rgb(255 255 255 / .85); font-size: 1rem; }
.contact-meta a { color: #fff; }
.contact-actions { display: grid; gap: .75rem; }
.contact-actions .btn { width: 100%; }
.contact :focus-visible { outline-color: #fff; }
@media (max-width: 960px) {
  .hero-grid { grid-template-columns: 1fr; min-height: 0; }
  .hero-copy { padding: 2.5rem 1.25rem 2.5rem; }
  .hero-media { aspect-ratio: 4 / 3; order: -1; }
  .hero-media img { border-bottom-left-radius: 0; }
  .facts { padding-top: 0; }
  .facts ul { gap: .75rem; }
  .facts li { padding: 1.1rem 1.25rem; }
  .facts ul, .services-grid, .sit-grid, .qa-grid, .team-grid, .costs-grid, .area-box, .faq-grid, .contact-inner { grid-template-columns: 1fr; }
  .steps { grid-template-columns: 1fr; text-align: left; }
  .steps::before { display: none; }
  .steps li { text-align: left; display: grid; grid-template-columns: 3rem 1fr; gap: 0 1rem; }
  .steps li::before { margin: 0; grid-row: span 2; }
  .steps p { margin: 0; }
  .qa-grid .photo { aspect-ratio: 4 / 3; }
}
"""

def entwurf_a():
    facts = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><strong>{t}</strong><span>{s}</span></li>'
                    for (t, s), ic in zip(FACTS, ["ph-hand-heart", "ph-house", "ph-calendar-check"]))
    sit = "".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in SITUATIONS)
    steps = "".join(f'<li class="r"><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    qa = "".join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in QUESTIONS)
    main = f"""
<section class="hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">{H1}</h1>
      <p class="lead rise">{SUB}</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
    <div class="hero-media rise">{img("beratung-tisch", "Tochter und Mutter besprechen Unterlagen am Küchentisch", 1800, 1200, eager=True)}</div>
  </div>
</section>
<section class="facts" aria-label="Das Wichtigste auf einen Blick"><div class="wrap"><ul data-group>{facts}</ul></div></section>

<section class="section">
  <div class="wrap sit-grid">
    <div class="sit-photos rise">
      <div class="photo">{img("rollator-betreuerin", "Betreuer stützt einen älteren Herrn mit Rollator im Wohnzimmer", 1800, 1350)}</div>
      <div class="photo">{img("fotoalbum", "Ältere Dame blättert in einem Fotoalbum", 1800, 1350)}</div>
      <div class="photo">{img("sohn-vater", "Sohn hilft seinem Vater mit dem Rollator", 1800, 1350)}</div>
    </div>
    <div class="rise">
      <h2>Wenn es zuhause allein nicht mehr geht</h2>
      <p class="lead" style="margin-top:1rem">Eine 24-Stunden-Betreuung hilft, damit Ihre Angehörigen in ihrem Zuhause bleiben können.</p>
      <div class="sit-list">{sit}</div>
    </div>
  </div>
</section>

<section class="section services" id="leistungen">
  <div class="wrap">
    <div class="services-head rise"><h2>Was Ihre Betreuungskraft übernimmt</h2><p class="lead">Sie lebt mit im Haushalt und ist da, bei den kleinen Handgriffen genauso wie in schwierigen Momenten.</p></div>
    <div class="services-grid" data-group>
      <div class="svc r"><h3>Im Alltag</h3>{checks(ALLTAG)}</div>
      <div class="svc r"><h3>In der Betreuung</h3>{checks(BETREUUNG)}</div>
      <div class="svc-short r" id="kurzzeitbetreuung"><h3>Kurzzeitbetreuung zuhause</h3><p>Auch für ein paar Wochen, zum Beispiel acht Wochen nach einer OP, als Auszeit für pflegende Angehörige oder bis ein Heimplatz frei wird.</p>{btn_form("btn-light")}</div>
    </div>
    <p class="svc-note">Medizinische Behandlungspflege wie Spritzen oder Wundversorgung übernimmt weiterhin Ihr ambulanter Pflegedienst. <a href="leistungen.html#24-stunden-betreuung">Alles zur 24-Stunden-Betreuung</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="steps-head rise"><h2>So einfach geht es los</h2><p class="lead">Vom ersten Anruf bis zur Anreise begleiten wir Sie persönlich.</p></div>
    <ol class="steps" data-group>{steps}</ol>
    <div class="steps-cta">{btn_call()}</div>
  </div>
</section>

<section class="section" id="betreuungskraefte" style="padding-top:0">
  <div class="wrap qa-grid">
    <div class="photo rise">{img("team-duo", "Alexandra und Elena Fanderl am Stehtisch mit Herzweg24-Tassen", 1800, 1301)}</div>
    <div class="rise"><h2>Was Familien uns zuerst fragen</h2><dl class="qa">{qa}</dl></div>
  </div>
</section>

<section class="section team" id="ueber-uns">
  <div class="wrap team-grid">
    <div class="rise">
      <h2>Wir sind Herzweg24</h2>
      <p class="lead">Ein Familienbetrieb, entstanden aus eigener Erfahrung.</p>
      <p>Als in unserer Familie Pflege nötig wurde, haben wir erlebt, wie viele Fragen offen bleiben und wie schwer gute Hilfe zu finden ist. Deshalb haben wir Herzweg24 gegründet.</p>
      <p>Alexandra bringt über acht Jahre Erfahrung aus der Pflege mit, Elena ist Sozialpädagogin. Gemeinsam mit Ralf sind wir Ihre festen Ansprechpartner, auch außerhalb der Telefonzeiten.</p>
      <a class="more-link" href="ueber-uns.html">Mehr über uns<i class="ph ph-arrow-right" aria-hidden="true"></i></a>
    </div>
    <figure class="team-photo rise"><div class="photo">{img("team-gruppe", "Alexandra, Ralf und Elena Fanderl vor dem Herzweg24-Logo", 1800, 1301)}</div><figcaption>Alexandra, Ralf und Elena Fanderl</figcaption></figure>
  </div>
</section>

<section class="section" id="kosten">
  <div class="wrap costs-grid">
    <div class="rise">
      <h2>Was kostet <span class="nowrap">24-Stunden-Pflege</span>?</h2>
      <p class="lead">Jede Situation ist anders, deshalb gibt es keinen Pauschalpreis. Nach dem Beratungsgespräch erhalten Sie ein klares Angebot.</p>
      <p class="hint"><strong>Gut zu wissen:</strong> Ab Pflegegrad 2 zahlt die Pflegekasse Pflegegeld. Viele Familien nutzen es, um einen Teil der Betreuung zu finanzieren.</p>
    </div>
    <div class="factors rise"><h3>Der Preis hängt vor allem ab von</h3>{checks(["dem Pflegeaufwand", "den Deutschkenntnissen der Betreuungskraft", "Einsätzen in der Nacht", "einem Führerschein", "der Betreuung von zwei Personen"])}<a href="kosten.html">Mehr zu Kosten und Zuschüssen</a></div>
  </div>
</section>

<section class="section area">
  <div class="wrap area-box rise">
    <div><h2>Für Familien in Amberg und der ganzen Oberpfalz</h2><p class="lead">Zum Beratungsgespräch kommen wir im Umkreis von etwa 50 km um Amberg zu Ihnen. Betreuungskräfte vermitteln wir in ganz Deutschland.</p></div>
    <p class="places"><strong>Unter anderem in:</strong> {PLACES}.</p>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Häufige Fragen zur <span class="nowrap">24-Stunden-Pflege</span></h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{faq_block()}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return page(A_CSS, "v-a", main)

# ---------------------------------------------------------------- Entwurf B
B_CSS = """
:root { --font: "Lexend", system-ui, sans-serif; --bg: #ffffff; --radius: 20px; }
body { font-size: 1.1rem; }
h1 { font-weight: 600; letter-spacing: -.03em; }
h2 { font-weight: 600; letter-spacing: -.025em; }
.hero { padding: 1rem clamp(.75rem, 1.5vw, 1.25rem) 0; }
.hero-frame { position: relative; border-radius: 28px; overflow: hidden; min-height: min(760px, calc(100dvh - 6.75rem)); display: flex; align-items: flex-end; }
.hero-media { position: absolute; inset: 0; }
.hero-media img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }
.hero-frame::after { content: ""; position: absolute; inset: 0; background: linear-gradient(to top, rgb(30 20 18 / .55), rgb(30 20 18 / 0) 55%); pointer-events: none; }
.hero-card { position: relative; z-index: 1; margin: clamp(1rem, 3vw, 2.5rem); max-width: 620px; background: #fff; border-radius: 22px; padding: clamp(1.75rem, 3vw, 2.75rem); box-shadow: 0 30px 60px -30px rgb(30 20 18 / .5); }
.hero-card h1 { font-size: clamp(2rem, 1.4rem + 2.2vw, 3.1rem); }
.hero-card .lead { margin-top: 1rem; font-size: 1.12rem; }
.hero-actions { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.75rem; }
.facts { padding-block: 2.5rem 0; }
.facts ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
.facts li { display: flex; gap: 1rem; align-items: flex-start; }
.facts .ph { width: 3rem; height: 3rem; flex-shrink: 0; display: grid; place-items: center; border-radius: 50%; background: var(--cream); color: var(--red); font-size: 1.4rem; }
.facts strong { display: block; font-weight: 600; }
.facts span { color: var(--ink-soft); font-size: .98rem; }
.center-head { text-align: center; max-width: 44rem; margin-inline: auto; }
.center-head .lead { margin: 1rem auto 0; }
.sit-cards { margin-top: 3rem; display: grid; grid-template-columns: 1.2fr 1fr 1fr; gap: 1.25rem; }
.sit-card { border-radius: var(--radius); overflow: hidden; background: var(--cream); display: flex; flex-direction: column; }
.sit-card .photo { border-radius: 0; aspect-ratio: 4 / 3; }
.sit-card:first-child .photo { aspect-ratio: 16 / 11; }
.sit-card div.txt { padding: 1.5rem 1.6rem 1.75rem; }
.sit-card h3 { margin-bottom: .35rem; }
.sit-card p { color: var(--ink-soft); font-size: 1.02rem; }
.services { background: var(--cream); border-radius: 32px; margin-inline: clamp(.75rem, 1.5vw, 1.25rem); }
.services-grid { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 5vw, 5rem); align-items: start; }
.services-grid .lead { margin-top: 1rem; }
.svc-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; }
.svc-cols h3 { margin-bottom: 1rem; }
.svc-note { margin-top: 1.75rem; color: var(--ink-soft); font-size: .98rem; }
.short { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
.short .photo { aspect-ratio: 4 / 3; }
.short p.lead { margin: 1rem 0 1.5rem; }
.short .check-list { margin-bottom: 2rem; }
.steps-band { background: var(--red); color: #fff; border-radius: 32px; margin-inline: clamp(.75rem, 1.5vw, 1.25rem); }
.steps-band h2 { color: #fff; }
.steps-band .lead { color: rgb(255 255 255 / .9); }
.steps { list-style: none; margin: 3rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; counter-reset: s; }
.steps li { counter-increment: s; background: rgb(255 255 255 / .1); border: 1px solid rgb(255 255 255 / .22); border-radius: var(--radius); padding: 1.75rem; }
.steps li::before { content: counter(s); display: block; font-size: 2.6rem; font-weight: 600; line-height: 1; margin-bottom: 1rem; color: #fff; opacity: .85; }
.steps h3 { color: #fff; margin-bottom: .4rem; }
.steps p { color: rgb(255 255 255 / .88); font-size: 1.02rem; }
.steps-cta { margin-top: 2.5rem; text-align: center; }
.qa-list { margin-top: 3rem; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.5rem; }
.qa-list dt { font-weight: 600; font-size: 1.2rem; padding-top: 1rem; border-top: 3px solid var(--red); }
.qa-list dd { margin: .5rem 0 0; color: var(--ink-soft); }
.team-grid { display: grid; grid-template-columns: 1fr 1.2fr; gap: clamp(2rem, 5vw, 5rem); align-items: center; }
.team-grid p + p { margin-top: 1rem; }
.team-grid .lead { margin: 1rem 0 1.25rem; }
.people { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
.people figure { margin: 0; }
.people .photo { aspect-ratio: 4 / 5; }
.people .photo img { aspect-ratio: 4 / 5; height: auto; }
.people figcaption { margin-top: .75rem; }
.people strong { display: block; font-weight: 600; font-size: 1rem; }
.people span { color: var(--ink-soft); font-size: .9rem; }
@media (max-width: 600px) { .people { gap: .6rem; } .people strong { font-size: .92rem; } .people span { font-size: .82rem; line-height: 1.4; } }
.costs { background: var(--cream); border-radius: 32px; margin-inline: clamp(.75rem, 1.5vw, 1.25rem); }
.costs-grid { display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 5rem); }
.costs-grid .lead { margin-top: 1rem; }
.hint { margin-top: 1.5rem; padding: 1.2rem 1.4rem; background: #fff; border-radius: 16px; color: var(--ink-soft); font-size: 1rem; }
.hint strong { color: var(--ink); }
.factors { background: #fff; border-radius: var(--radius); padding: 1.9rem; }
.factors h3 { margin-bottom: 1rem; }
.factors a { display: inline-block; margin-top: 1.3rem; font-weight: 600; }
.area p.places { margin: 1.5rem auto 0; max-width: 60ch; color: var(--ink-soft); text-align: center; }
.faq-wrap { max-width: 860px; margin: 3rem auto 0; }
.contact-card { background: var(--ink); color: #fff; border-radius: 32px; padding: clamp(2rem, 5vw, 4.5rem); }
.contact-inner { display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(2rem, 5vw, 4rem); align-items: center; }
.contact h2 { color: #fff; }
.contact .lead { color: rgb(255 255 255 / .8); margin-top: 1rem; }
.contact-phone { display: inline-block; margin-top: 1.6rem; font-size: clamp(2rem, 1.4rem + 2vw, 2.9rem); font-weight: 600; color: #fff; text-decoration: none; }
.contact-meta { margin-top: .5rem; color: rgb(255 255 255 / .75); font-size: .98rem; }
.contact-meta a { color: #fff; }
.contact-actions { display: grid; gap: .75rem; }
.contact-actions .btn { width: 100%; }
.contact .btn-light { background: var(--red-dark); color: #fff; }
.contact :focus-visible { outline-color: #fff; }
@media (max-width: 960px) {
  .facts ul, .sit-cards, .services-grid, .short, .steps, .qa-list, .team-grid, .costs-grid, .contact-inner { grid-template-columns: 1fr; }
  .svc-cols { grid-template-columns: 1fr; }
  .hero-frame { min-height: 0; display: block; }
  .hero-media { position: relative; aspect-ratio: 4 / 3; }
  .hero-frame::after { display: none; }
  .hero-card { margin: -2.5rem .75rem 0; }
  .facts ul { gap: 1.25rem; }
}
"""

def entwurf_b():
    facts = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><div><strong>{t}</strong><span>{s}</span></div></li>'
                    for (t, s), ic in zip(FACTS, ["ph-hand-heart", "ph-house", "ph-calendar-check"]))
    pics = [("rollator-betreuerin", "Betreuer stützt einen älteren Herrn mit Rollator im Wohnzimmer"),
            ("fotoalbum", "Ältere Dame blättert in einem Fotoalbum"),
            ("beratung-tisch", "Tochter und Mutter am Küchentisch")]
    sit = "".join(f'<article class="sit-card r"><div class="photo">{img(p, a, 1800, 1350)}</div><div class="txt"><h3>{t}</h3><p>{d}</p></div></article>'
                  for (t, d), (p, a) in zip(SITUATIONS, pics))
    steps = "".join(f'<li class="r"><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    qa = "".join(f'<div class="r"><dt>{q}</dt><dd>{a}</dd></div>' for q, a in QUESTIONS)
    main = f"""
<section class="hero">
  <div class="hero-frame">
    <div class="hero-media rise">{img("kaffee-kueche", "Betreuerin und ältere Dame beim Kaffee in der Küche", 1800, 1200, eager=True)}</div>
    <div class="hero-card">
      <h1 class="rise">{H1}</h1>
      <p class="lead rise">{SUB}</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
  </div>
</section>
<section class="facts" aria-label="Das Wichtigste auf einen Blick"><div class="wrap"><ul data-group>{facts}</ul></div></section>

<section class="section">
  <div class="wrap">
    <div class="center-head rise"><h2>Wenn es zuhause allein nicht mehr geht</h2><p class="lead">Eine 24-Stunden-Betreuung hilft, damit Ihre Angehörigen in ihrem Zuhause bleiben können.</p></div>
    <div class="sit-cards" data-group>{sit}</div>
  </div>
</section>

<section class="section services" id="leistungen">
  <div class="wrap services-grid">
    <div class="rise"><h2>Was Ihre Betreuungskraft übernimmt</h2><p class="lead">Sie lebt mit im Haushalt und ist da, bei den kleinen Handgriffen genauso wie in schwierigen Momenten.</p><p class="svc-note">Medizinische Behandlungspflege wie Spritzen oder Wundversorgung übernimmt weiterhin Ihr ambulanter Pflegedienst.</p></div>
    <div class="svc-cols rise"><div><h3>Im Alltag</h3>{checks(ALLTAG)}</div><div><h3>In der Betreuung</h3>{checks(BETREUUNG)}</div></div>
  </div>
</section>

<section class="section" id="kurzzeitbetreuung">
  <div class="wrap short">
    <div class="rise">
      <h2>Kurzzeitbetreuung zuhause</h2>
      <p class="lead">Nicht jede Situation ist auf Dauer. Eine Betreuungskraft unterstützt auch für einen begrenzten Zeitraum, zum Beispiel für acht Wochen.</p>
      {checks(["Nach einer OP oder Krankheit", "Als Auszeit für pflegende Angehörige", "Bis ein Heimplatz frei wird"])}
      {btn_form()}
    </div>
    <div class="photo rise">{img("sohn-vater", "Sohn hilft seinem Vater mit dem Rollator", 1800, 1350)}</div>
  </div>
</section>

<section class="section steps-band">
  <div class="wrap">
    <div class="center-head rise"><h2>So einfach geht es los</h2><p class="lead">Vom ersten Anruf bis zur Anreise begleiten wir Sie persönlich.</p></div>
    <ol class="steps" data-group>{steps}</ol>
    <div class="steps-cta">{btn_call("btn-light")}</div>
  </div>
</section>

<section class="section" id="betreuungskraefte">
  <div class="wrap">
    <div class="center-head rise"><h2>Was Familien uns zuerst fragen</h2></div>
    <dl class="qa-list" data-group>{qa}</dl>
  </div>
</section>

<section class="section" id="ueber-uns" style="padding-top:0">
  <div class="wrap team-grid">
    <div class="rise">
      <h2>Wir sind Herzweg24</h2>
      <p class="lead">Ein Familienbetrieb, entstanden aus eigener Erfahrung.</p>
      <p>Als in unserer Familie Pflege nötig wurde, haben wir erlebt, wie viele Fragen offen bleiben und wie schwer gute Hilfe zu finden ist. Deshalb haben wir Herzweg24 gegründet.</p>
      <p>Alexandra bringt über acht Jahre Erfahrung aus der Pflege mit, Elena ist Sozialpädagogin. Gemeinsam mit Ralf sind wir Ihre festen Ansprechpartner.</p>
    </div>
    <div data-group>{people_block()}</div>
  </div>
</section>

<section class="section costs" id="kosten">
  <div class="wrap costs-grid">
    <div class="rise">
      <h2>Was kostet <span class="nowrap">24-Stunden-Pflege</span>?</h2>
      <p class="lead">Jede Situation ist anders, deshalb gibt es keinen Pauschalpreis. Nach dem Beratungsgespräch erhalten Sie ein klares Angebot.</p>
      <p class="hint"><strong>Gut zu wissen:</strong> Ab Pflegegrad 2 zahlt die Pflegekasse Pflegegeld. Viele Familien nutzen es, um einen Teil der Betreuung zu finanzieren.</p>
    </div>
    <div class="factors rise"><h3>Der Preis hängt vor allem ab von</h3>{checks(["dem Pflegeaufwand", "den Deutschkenntnissen", "Einsätzen in der Nacht", "einem Führerschein", "der Betreuung von zwei Personen"])}<a href="#kosten">Mehr zu Kosten und Zuschüssen</a></div>
  </div>
</section>

<section class="section area">
  <div class="wrap rise">
    <div class="center-head"><h2>Für Familien in Amberg und der ganzen Oberpfalz</h2><p class="lead">Zum Beratungsgespräch kommen wir im Umkreis von etwa 50 km um Amberg zu Ihnen. Betreuungskräfte vermitteln wir in ganz Deutschland.</p></div>
    <p class="places">{PLACES}</p>
  </div>
</section>

<section class="section" id="faq" style="padding-top:0">
  <div class="wrap">
    <div class="center-head rise"><h2>Häufige Fragen zur <span class="nowrap">24-Stunden-Pflege</span></h2></div>
    <div class="faq-wrap rise">{faq_block()}</div>
  </div>
</section>

<section class="section contact" id="kontakt" style="padding-top:0"><div class="wrap"><div class="contact-card">{contact_block(dark=True)}</div></div></section>
"""
    return page(B_CSS, "v-b", main)

# ---------------------------------------------------------------- Entwurf C
C_CSS = """
:root { --font: "Albert Sans", system-ui, sans-serif; --bg: #faf6f1; --radius: 4px; }
h1 { font-size: clamp(2.5rem, 1.4rem + 4.2vw, 5rem); letter-spacing: -.035em; line-height: 1.02; }
h2 { letter-spacing: -.03em; }
.btn { border-radius: var(--radius); }
.mobile-bar a { border-radius: var(--radius); }
.hero { padding-block: clamp(5rem, 3rem + 6vw, 8rem) 0; }
.hero-top { display: grid; grid-template-columns: 1.8fr 1fr; gap: clamp(2rem, 4vw, 4rem); align-items: end; }
.hero-top h1 { max-width: 17ch; font-size: clamp(2.4rem, 1.4rem + 3.2vw, 4.3rem); }
.hero-side .lead { font-size: 1.2rem; }
.hero-actions { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.75rem; }
.hero-mosaic { margin-top: clamp(2.5rem, 4vw, 4rem); display: grid; grid-template-columns: 2.2fr 1fr 1fr; gap: .75rem; height: clamp(320px, 38vw, 520px); }
.hero-mosaic .photo { border-radius: var(--radius); height: 100%; }
.facts { border-bottom: 1px solid var(--line); }
.facts ul { list-style: none; margin: 0; padding: 2rem 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
.facts li { padding-left: 1.25rem; border-left: 2px solid var(--red); }
.facts strong { display: block; font-weight: 600; font-size: 1.1rem; }
.facts span { color: var(--ink-soft); font-size: 1rem; }
.sit { display: grid; grid-template-columns: 1fr 1.4fr; gap: clamp(2rem, 6vw, 6rem); }
.sit-rows { display: grid; }
.sit-rows div { display: grid; grid-template-columns: 1fr 1.4fr; gap: 1.5rem; padding-block: 1.6rem; border-top: 1px solid var(--line); }
.sit-rows div:last-child { border-bottom: 1px solid var(--line); }
.sit-rows p { color: var(--ink-soft); }
.services { background: #fff; }
.svc-layout { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0; border: 1px solid var(--line); }
.svc-layout > div { padding: clamp(1.75rem, 3vw, 2.5rem); }
.svc-layout > div + div { border-left: 1px solid var(--line); }
.svc-layout h3 { margin-bottom: 1.1rem; }
.svc-intro .lead { margin-top: 1rem; font-size: 1.1rem; }
.svc-note { margin-top: 1.5rem; color: var(--ink-soft); font-size: .98rem; }
.short-band { background: var(--red); color: #fff; }
.short-grid { display: grid; grid-template-columns: 1fr 1fr; align-items: stretch; }
.short-grid .photo { border-radius: 0; min-height: 460px; }
.short-copy { padding: clamp(3rem, 6vw, 6rem) clamp(1.5rem, 6vw, 6rem); align-self: center; }
.short-copy h2 { color: #fff; }
.short-copy p { color: rgb(255 255 255 / .9); margin: 1rem 0 1.5rem; max-width: 46ch; }
.short-copy .check-list { margin-bottom: 2rem; }
.short-copy .check-list .ph { color: #fff; }
.steps { list-style: none; margin: 3rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 3rem; counter-reset: s; }
.steps li { counter-increment: s; }
.steps li::before { content: counter(s, decimal-leading-zero); display: block; font-size: clamp(3rem, 2rem + 3vw, 4.5rem); font-weight: 700; color: var(--red); line-height: 1; letter-spacing: -.04em; margin-bottom: 1rem; }
.steps h3 { margin-bottom: .4rem; }
.steps p { color: var(--ink-soft); }
.steps-cta { margin-top: 2.75rem; }
.qa-grid { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.qa-grid .photo { aspect-ratio: 4 / 5; }
.qa-grid .photo img { object-position: 58% 40%; }
.qa dl { margin: 2rem 0 0; }
.qa dt { font-weight: 600; font-size: 1.25rem; margin-top: 1.75rem; }
.qa dd { margin: .4rem 0 0; color: var(--ink-soft); }
.team { background: #fff; }
.team-top { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 6vw, 6rem); align-items: end; }
.team-top p + p { margin-top: 1rem; }
.people { margin-top: 3rem; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .75rem; }
.people figure { margin: 0; }
.people .photo { aspect-ratio: 4 / 5; }
.people .photo img { aspect-ratio: 4 / 5; height: auto; }
.people figcaption { margin-top: .9rem; }
.people strong { display: block; font-weight: 600; font-size: 1.1rem; }
.people span { color: var(--ink-soft); font-size: .98rem; }
@media (max-width: 600px) { .people { gap: .6rem; } .people strong { font-size: .92rem; } .people span { font-size: .82rem; line-height: 1.4; } }
.costs-grid { display: grid; grid-template-columns: 1.2fr 1fr; gap: clamp(2rem, 6vw, 6rem); }
.costs-grid .lead { margin-top: 1rem; }
.hint { margin-top: 1.5rem; padding-left: 1.2rem; border-left: 2px solid var(--red); color: var(--ink-soft); font-size: 1.02rem; }
.hint strong { color: var(--ink); }
.factors h3 { margin-bottom: 1rem; }
.factors a { display: inline-block; margin-top: 1.3rem; font-weight: 600; }
.area { background: var(--cream); }
.area-grid { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(2rem, 6vw, 6rem); }
.area-grid .lead { margin-top: 1rem; }
.area-grid .places { color: var(--ink-soft); font-size: 1.1rem; }
.faq-grid { display: grid; grid-template-columns: 1fr 1.4fr; gap: clamp(2rem, 6vw, 6rem); }
.faq-grid .lead { margin-top: 1rem; }
.contact { background: var(--ink); color: #fff; }
.contact-inner { display: grid; grid-template-columns: 1.2fr .8fr; gap: clamp(2rem, 6vw, 6rem); align-items: end; }
.contact h2 { color: #fff; font-size: clamp(2.2rem, 1.4rem + 3vw, 3.8rem); }
.contact .lead { color: rgb(255 255 255 / .78); margin-top: 1rem; }
.contact-phone { display: inline-block; margin-top: 1.75rem; font-size: clamp(2rem, 1.4rem + 2.4vw, 3.2rem); font-weight: 700; color: #fff; text-decoration: none; letter-spacing: -.02em; }
.contact-meta { margin-top: .5rem; color: rgb(255 255 255 / .7); font-size: .98rem; }
.contact-meta a { color: #fff; }
.contact-actions { display: grid; gap: .75rem; }
.contact-actions .btn { width: 100%; }
.contact .btn-light { background: var(--red-dark); color: #fff; }
.contact :focus-visible { outline-color: #fff; }
@media (max-width: 960px) {
  .hero-top, .sit, .svc-layout, .short-grid, .steps, .qa-grid, .team-top, .costs-grid, .area-grid, .faq-grid, .contact-inner, .facts ul { grid-template-columns: 1fr; }
  .svc-layout > div + div { border-left: 0; border-top: 1px solid var(--line); }
  .hero-mosaic { grid-template-columns: 1fr 1fr; height: auto; }
  .hero-mosaic .photo:first-child { grid-column: 1 / -1; aspect-ratio: 4 / 3; }
  .hero-mosaic .photo { aspect-ratio: 1; }
  .sit-rows div { grid-template-columns: 1fr; gap: .3rem; }
  .short-grid .photo { min-height: 0; aspect-ratio: 4 / 3; }
  .qa-grid .photo { aspect-ratio: 4 / 3; }
  .facts ul { gap: 1.25rem; }
}
"""

def entwurf_c():
    facts = "".join(f'<li class="r"><strong>{t}</strong><span>{s}</span></li>' for t, s in FACTS)
    sit = "".join(f'<div class="r"><h3>{t}</h3><p>{d}</p></div>' for t, d in SITUATIONS)
    steps = "".join(f'<li class="r"><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    qa = "".join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in QUESTIONS)
    main = f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-top">
      <h1 class="rise">{H1}</h1>
      <div class="hero-side">
        <p class="lead rise">{SUB}</p>
        <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
      </div>
    </div>
    <div class="hero-mosaic">
      <div class="photo hero-media rise">{img("beratung-tisch", "Tochter und Mutter besprechen Unterlagen am Küchentisch", 1800, 1200, eager=True)}</div>
      <div class="photo hero-media rise">{img("rollator-betreuerin", "Betreuer stützt einen älteren Herrn mit Rollator", 1800, 1350)}</div>
      <div class="photo hero-media rise">{img("fotoalbum", "Ältere Dame mit Fotoalbum", 1800, 1350)}</div>
    </div>
  </div>
</section>
<section class="facts" aria-label="Das Wichtigste auf einen Blick"><div class="wrap"><ul data-group>{facts}</ul></div></section>

<section class="section">
  <div class="wrap sit">
    <div class="rise"><h2>Wenn es zuhause allein nicht mehr geht</h2><p class="lead" style="margin-top:1rem">Eine 24-Stunden-Betreuung hilft, damit Ihre Angehörigen in ihrem Zuhause bleiben können.</p></div>
    <div class="sit-rows" data-group>{sit}</div>
  </div>
</section>

<section class="section services" id="leistungen">
  <div class="wrap">
    <div class="svc-layout rise">
      <div class="svc-intro"><h2>Was Ihre Betreuungskraft übernimmt</h2><p class="lead">Sie lebt mit im Haushalt und ist da, bei den kleinen Handgriffen genauso wie in schwierigen Momenten.</p></div>
      <div><h3>Im Alltag</h3>{checks(ALLTAG)}</div>
      <div><h3>In der Betreuung</h3>{checks(BETREUUNG)}</div>
    </div>
    <p class="svc-note">Medizinische Behandlungspflege wie Spritzen oder Wundversorgung übernimmt weiterhin Ihr ambulanter Pflegedienst.</p>
  </div>
</section>

<section class="short-band" id="kurzzeitbetreuung">
  <div class="short-grid">
    <div class="photo">{img("sohn-vater", "Sohn hilft seinem Vater mit dem Rollator", 1800, 1350)}</div>
    <div class="short-copy rise">
      <h2>Kurzzeitbetreuung zuhause</h2>
      <p>Nicht jede Situation ist auf Dauer. Eine Betreuungskraft unterstützt auch für einen begrenzten Zeitraum, zum Beispiel für acht Wochen.</p>
      {checks(["Nach einer OP oder Krankheit", "Als Auszeit für pflegende Angehörige", "Bis ein Heimplatz frei wird"])}
      {btn_form("btn-light")}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="rise" style="max-width:40rem"><h2>So einfach geht es los</h2><p class="lead" style="margin-top:1rem">Vom ersten Anruf bis zur Anreise begleiten wir Sie persönlich.</p></div>
    <ol class="steps" data-group>{steps}</ol>
    <div class="steps-cta">{btn_call()}</div>
  </div>
</section>

<section class="section qa" id="betreuungskraefte" style="padding-top:0">
  <div class="wrap qa-grid">
    <div class="rise"><h2>Was Familien uns zuerst fragen</h2><dl>{qa}</dl></div>
    <div class="photo rise">{img("team-duo", "Alexandra und Elena Fanderl am Stehtisch mit Herzweg24-Tassen", 1800, 1301)}</div>
  </div>
</section>

<section class="section team" id="ueber-uns">
  <div class="wrap">
    <div class="team-top rise">
      <div><h2>Wir sind Herzweg24</h2><p class="lead" style="margin-top:1rem">Ein Familienbetrieb, entstanden aus eigener Erfahrung.</p></div>
      <div><p>Als in unserer Familie Pflege nötig wurde, haben wir erlebt, wie viele Fragen offen bleiben und wie schwer gute Hilfe zu finden ist. Deshalb haben wir Herzweg24 gegründet.</p><p>Alexandra bringt über acht Jahre Erfahrung aus der Pflege mit, Elena ist Sozialpädagogin. Gemeinsam mit Ralf sind wir Ihre festen Ansprechpartner.</p></div>
    </div>
    <div data-group>{people_block()}</div>
  </div>
</section>

<section class="section" id="kosten">
  <div class="wrap costs-grid">
    <div class="rise">
      <h2>Was kostet <span class="nowrap">24-Stunden-Pflege</span>?</h2>
      <p class="lead">Jede Situation ist anders, deshalb gibt es keinen Pauschalpreis. Nach dem Beratungsgespräch erhalten Sie ein klares Angebot.</p>
      <p class="hint"><strong>Gut zu wissen:</strong> Ab Pflegegrad 2 zahlt die Pflegekasse Pflegegeld. Viele Familien nutzen es, um einen Teil der Betreuung zu finanzieren.</p>
    </div>
    <div class="factors rise"><h3>Der Preis hängt vor allem ab von</h3>{checks(["dem Pflegeaufwand", "den Deutschkenntnissen", "Einsätzen in der Nacht", "einem Führerschein", "der Betreuung von zwei Personen"])}<a href="#kosten">Mehr zu Kosten und Zuschüssen</a></div>
  </div>
</section>

<section class="section area">
  <div class="wrap area-grid rise">
    <div><h2>Für Familien in Amberg und der ganzen Oberpfalz</h2><p class="lead">Zum Beratungsgespräch kommen wir im Umkreis von etwa 50 km um Amberg zu Ihnen. Betreuungskräfte vermitteln wir in ganz Deutschland.</p></div>
    <p class="places">{PLACES}</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Häufige Fragen zur <span class="nowrap">24-Stunden-Pflege</span></h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{faq_block()}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return page(C_CSS, "v-c", main)


# ---------------------------------------------------------------- Startseite (finale Version)
# Zusammengeführt nach Kundenwunsch (28.11.2026): Grundgerüst und Stil aus A,
# Situationen aus B, Leistungen und Kurzzeitpflege aus C, plus Alltagsbegleitung und Infoband.
INFO = '<strong>Neu bei Herzweg24:</strong> Kurzzeitbetreuung zuhause, zum Beispiel nach einem Krankenhausaufenthalt. <a href="leistungen.html#kurzzeitbetreuung">Mehr erfahren</a>'
KI_LABEL = '<span class="ki-label">KI-generiert</span>'
ALLTAG_REGIONEN = ["Stadt Amberg", "Landkreis Amberg-Sulzbach", "Stadt Weiden", "Landkreis Neustadt a. d. Waldnaab", "Landkreis Schwandorf"]
ALLTAGSBEGLEITUNG = ["Gesellschaft, Gespräche und Spaziergänge", "Begleitung zu Arztterminen und Einkäufen", "Entlastung für pflegende Angehörige"]

F_CSS = A_CSS + """
.infobar { position: relative; display: flex; align-items: center; background: var(--red-dark); color: #fff; font-size: .98rem; min-height: 2.6rem; overflow: hidden; }
.infobar .ph { font-size: 1.15rem; flex-shrink: 0; }
/* Laufband: zwei identische Gruppen, die Spur wandert um genau eine Gruppenbreite */
.ticker { flex: 1; min-width: 0; overflow: hidden; -webkit-mask-image: linear-gradient(90deg, transparent, #000 4%, #000 92%, transparent); mask-image: linear-gradient(90deg, transparent, #000 4%, #000 92%, transparent); }
.ticker-track { display: flex; width: max-content; animation: ticker 60s linear infinite; }
.ticker-group { display: flex; flex: none; }
.ticker-item { display: inline-flex; align-items: center; gap: .55rem; padding: .45rem 0; margin-right: 6rem; white-space: nowrap; }
@keyframes ticker { to { transform: translateX(-50%); } }
.infobar:hover .ticker-track, .infobar:focus-within .ticker-track, .infobar.paused .ticker-track { animation-play-state: paused; }
.ticker-toggle { flex: none; display: grid; place-items: center; width: 2.6rem; height: 2.6rem; margin-right: .25rem; background: none; border: 0; color: #fff; cursor: pointer; border-radius: 999px; opacity: .85; transition: opacity 160ms var(--ease-out), background-color 160ms var(--ease-out); }
.ticker-toggle .ph { font-size: 1rem; }
.ticker-toggle:hover { opacity: 1; background: rgb(255 255 255 / .12); }
.ticker-toggle:focus-visible { outline: 2px solid #fff; outline-offset: -4px; opacity: 1; }
@media (prefers-reduced-motion: reduce) {
  .ticker { -webkit-mask-image: none; mask-image: none; }
  .ticker-track { animation: none; width: auto; justify-content: center; }
  .ticker-group[aria-hidden], .ticker-item + .ticker-item, .ticker-toggle { display: none; }
  .ticker-group { flex: 1; justify-content: center; }
  .ticker-item { margin: 0; white-space: normal; text-align: center; padding-inline: 1rem; }
}
.infobar a { color: #fff; font-weight: 600; text-decoration: underline; text-underline-offset: .2em; white-space: nowrap; }
.infobar a:hover { text-decoration-thickness: 2px; }
.infobar a:focus-visible { outline: 2px solid #fff; outline-offset: 2px; border-radius: 2px; }
.center-head { text-align: center; max-width: 44rem; margin-inline: auto; }
.center-head .lead { margin: 1rem auto 0; }
.sit-cards { margin-top: 3rem; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1.25rem; align-items: stretch; }
.sit-card { border-radius: var(--radius); overflow: hidden; background: var(--cream); display: flex; flex-direction: column; height: 100%; }
.sit-card .photo { border-radius: 0; aspect-ratio: 4 / 3; flex-shrink: 0; }
.sit-card .txt { flex: 1; padding: 1.5rem 1.6rem 1.75rem; }
.sit-card h3 { margin-bottom: .35rem; }
.sit-card p { color: var(--ink-soft); font-size: 1.02rem; }
/* Einheitlicher Rhythmus: jede Sektion hat oben und unten den vollen Abstand. */
.services { background: transparent; }
#kosten { padding-bottom: clamp(4.5rem, 3rem + 5vw, 8rem); }
.area-box { padding-top: clamp(4.5rem, 3rem + 5vw, 8rem); }
.short-band { padding-bottom: clamp(4.5rem, 3rem + 5vw, 8rem); }
.svc-layout { background: #fff; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1px solid var(--line); border-radius: var(--radius); }
.svc-layout > div { padding: clamp(1.75rem, 3vw, 2.5rem); }
.svc-layout > div + div { border-left: 1px solid var(--line); }
.svc-layout h3 { margin-bottom: 1.1rem; }
.svc-intro .lead { margin-top: 1rem; font-size: 1.1rem; }
.short-band { padding-inline: clamp(0rem, 2vw, 1.25rem); }
.short-grid { display: grid; grid-template-columns: 1fr 1fr; align-items: stretch; background: var(--red); color: #fff; border-radius: var(--radius); overflow: hidden; max-width: 1400px; margin-inline: auto; }
.short-grid .photo { border-radius: 0; min-height: 480px; }
.short-copy { position: relative; padding: clamp(3rem, 6vw, 5.5rem) clamp(1.5rem, 5vw, 5rem); align-self: center; }
.short-copy h2 { color: #fff; max-width: 14ch; }
.short-copy p { color: rgb(255 255 255 / .92); margin: 1rem 0 1.5rem; max-width: 44ch; }
.short-copy .check-list { margin-bottom: 2rem; }
.short-copy .check-list .ph { color: #fff; }
.short-logo { position: absolute; top: clamp(1.25rem, 3vw, 2.25rem); right: clamp(1.25rem, 3vw, 2.25rem); width: clamp(96px, 9vw, 132px); aspect-ratio: 1; border-radius: 50%; background: #fff; padding: 5px; box-shadow: 0 10px 24px -12px rgb(36 31 30 / .45); }
.short-logo img { width: 100%; height: 100%; }
.everyday { background: var(--cream); }
.photo, .sit-card .photo { position: relative; }
.ki-label { position: absolute; right: .75rem; bottom: .75rem; z-index: 2; display: inline-flex; align-items: center; gap: .3rem; padding: .3rem .6rem; border-radius: 999px; background: rgba(28, 24, 22, .72); color: #fff; font-size: .75rem; font-weight: 600; letter-spacing: .01em; line-height: 1; pointer-events: none; }
.ki-label .ph { font-size: .85rem; }
.everyday-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.everyday-copy .everyday-box { margin-top: 2rem; }
.everyday-media .photo { aspect-ratio: 4 / 3; }
.everyday-area { margin-top: 1.5rem; }
.everyday-area-title { display: flex; align-items: center; gap: .5rem; font-weight: 600; color: var(--ink); margin-bottom: .85rem; }
.everyday-area-title .ph { color: var(--red); font-size: 1.35rem; }
.everyday-area ul { list-style: none; display: flex; flex-wrap: wrap; gap: .5rem; padding: 0; margin: 0; }
.everyday-area li { background: #fff; border: 1px solid var(--line); border-radius: 999px; padding: .45rem .95rem; font-size: .95rem; color: var(--ink); }
.everyday-grid .lead { margin-top: 1rem; }
.everyday-box { background: #fff; border-radius: var(--radius); padding: clamp(1.75rem, 3vw, 2.5rem); box-shadow: 0 10px 30px -22px rgb(122 53 54 / .45); }
.everyday-box h3 { margin-bottom: 1.1rem; }
.everyday-box .kasse { display: flex; gap: .75rem; align-items: flex-start; margin-top: 1.5rem; padding-top: 1.25rem; border-top: 1px solid var(--line); color: var(--ink-soft); font-size: 1rem; }
.everyday-box .kasse .ph { color: var(--red); font-size: 1.5rem; flex-shrink: 0; }
.everyday-box .kasse strong { color: var(--ink); }
.everyday .hero-actions { margin-top: 2rem; }
.more-link { display: inline-flex; align-items: center; gap: .4rem; font-weight: 600; color: var(--red-dark); text-decoration: none; padding: .75rem .25rem; }
.more-link.light { color: #fff; }
.more-link .ph { transition: transform 220ms var(--ease-out); }
@media (hover: hover) and (pointer: fine) { .more-link:hover .ph { transform: translateX(3px); } }
.short-copy .hero-actions { margin-top: 0; align-items: center; }
@media (max-width: 960px) {
  .sit-cards, .svc-layout, .short-grid, .everyday-grid { grid-template-columns: 1fr; }
  .everyday-media { order: -1; }
  .svc-layout > div + div { border-left: 0; border-top: 1px solid var(--line); }
  .short-band { padding-inline: 0; }
  .short-grid { border-radius: 0; }
  .short-grid .photo { min-height: 0; aspect-ratio: 4 / 3; }
  .short-logo { position: static; display: block; width: 92px; margin-bottom: 1.5rem; }
  .infobar { font-size: .92rem; }
}
"""

H1_OPF = '24-Stunden-Pflege zuhause in der <span class="accent">ganzen Oberpfalz</span>'

def startseite():
    facts = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><strong>{t}</strong><span>{s}</span></li>'
                    for (t, s), ic in zip(FACTS, ["ph-hand-heart", "ph-house", "ph-calendar-check"]))
    pics = [("rollator-betreuerin", "Betreuer stützt einen älteren Herrn mit Rollator im Wohnzimmer"),
            ("demenz-ki", "Nachdenkliche ältere Dame am Tisch (KI-generiertes Bild)"),
            ("kraft-ehepaar", "Ältere Frau tröstet ihren erschöpften Mann auf dem Sofa")]
    sit = "".join(f'<article class="sit-card r"><div class="photo">{img(p, a, 1800, 1350)}{KI_LABEL if p.endswith("-ki") else ""}</div><div class="txt"><h3>{t}</h3><p>{d}</p></div></article>'
                  for (t, d), (p, a) in zip(SITUATIONS, pics))
    steps = "".join(f'<li class="r"><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)
    qa = "".join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in QUESTIONS)
    main = f"""
<section class="hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">{H1_OPF}</h1>
      <p class="lead rise">{SUB}</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
    <div class="hero-media rise">{img("beratung-ki", "Beraterin und ältere Dame besprechen Unterlagen am Tisch (KI-generiertes Bild)", 1536, 1024, eager=True)}{KI_LABEL}</div>
  </div>
</section>
<section class="facts" aria-label="Das Wichtigste auf einen Blick"><div class="wrap"><ul data-group>{facts}</ul></div></section>

<section class="section">
  <div class="wrap">
    <div class="center-head rise"><h2>Wenn es zuhause allein nicht mehr geht</h2><p class="lead">Eine 24-Stunden-Betreuung hilft, damit Ihre Angehörigen in ihrem Zuhause bleiben können.</p></div>
    <div class="sit-cards" data-group>{sit}</div>
  </div>
</section>

<section class="section services" id="leistungen">
  <div class="wrap">
    <div class="svc-layout rise">
      <div class="svc-intro"><h2>Was Ihre Betreuungskraft übernimmt</h2><p class="lead">Sie lebt mit im Haushalt und ist da, bei den kleinen Handgriffen genauso wie in schwierigen Momenten.</p></div>
      <div><h3>Im Alltag</h3>{checks(ALLTAG)}</div>
      <div><h3>In der Betreuung</h3>{checks(BETREUUNG)}</div>
    </div>
    <p class="svc-note">Medizinische Behandlungspflege wie Spritzen oder Wundversorgung übernimmt weiterhin Ihr ambulanter Pflegedienst.</p>
  </div>
</section>

<section class="short-band" id="kurzzeitpflege">
  <div class="short-grid rise">
    <div class="photo">{img("sohn-vater", "Sohn hilft seinem Vater mit dem Rollator", 1800, 1350)}</div>
    <div class="short-copy">
      <span class="short-logo"><img src="assets/img/logo-herzweg24-360.png" width="180" height="180" alt="Logo Betreuungsdienst Herzweg24" loading="lazy"></span>
      <h2>Kurzzeitbetreuung zuhause</h2>
      <p>Nicht jede Situation ist auf Dauer. Eine Betreuungskraft unterstützt auch für einen begrenzten Zeitraum, zum Beispiel für acht Wochen.</p>
      {checks(["Nach einer OP oder Krankheit", "Als Auszeit für pflegende Angehörige", "Bis ein Heimplatz frei wird"])}
      <div class="hero-actions">{btn_form("btn-light")}<a class="more-link light" href="leistungen.html#kurzzeitbetreuung">Mehr zur Kurzzeitbetreuung<i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
  </div>
</section>

<section class="section everyday" id="alltagsbegleitung">
  <div class="wrap everyday-grid">
    <div class="everyday-copy rise">
      <h2>Alltagsbegleitung mit Kassenzulassung</h2>
      <p class="lead">Nicht jeder braucht gleich eine Betreuung rund um die Uhr. Unsere Alltagsbegleiter kommen stundenweise zu Ihren Angehörigen nach Hause.</p>
      <div class="everyday-box">
        <h3>Dabei unterstützen wir</h3>
        {checks(ALLTAGSBEGLEITUNG)}
        <p class="kasse"><i class="ph ph-hand-heart" aria-hidden="true"></i><span><strong>Über die Pflegekasse abrechenbar.</strong> Die Kosten können über den Entlastungsbetrag laufen, schon ab Pflegegrad 1.</span></p>
      </div>
      <div class="hero-actions">{btn_call()}<a class="more-link" href="leistungen.html#alltagsbegleitung">Mehr zur Alltagsbegleitung<i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
    <div class="everyday-media rise">
      <div class="photo">{img("einkauf-begleitung", "Alltagsbegleiterin hilft einer Seniorin beim Einkaufen", 1800, 1350)}</div>
      <div class="everyday-area">
        <p class="everyday-area-title"><i class="ph ph-map-pin" aria-hidden="true"></i>Alltagsbegleitung bieten wir an in</p>
        <ul>{"".join(f"<li>{r}</li>" for r in ALLTAG_REGIONEN)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="steps-head rise"><h2>So einfach geht’s</h2><p class="lead">Vom ersten Anruf bis zur Anreise begleiten wir Sie persönlich.</p></div>
    <ol class="steps" data-group>{steps}</ol>
    <div class="steps-cta">{btn_call()}</div>
  </div>
</section>

<section class="section" id="betreuungskraefte">
  <div class="wrap qa-grid">
    <div class="photo rise">{img("team-duo", "Alexandra und Elena Fanderl am Stehtisch mit Herzweg24-Tassen", 1800, 1301)}</div>
    <div class="rise"><h2>Was Familien uns zuerst fragen</h2><dl class="qa">{qa}</dl><a class="more-link" href="betreuungskraefte.html">Mehr über unsere Betreuungskräfte<i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
  </div>
</section>

<section class="section team" id="ueber-uns">
  <div class="wrap team-grid">
    <div class="rise">
      <h2>Wir sind Herzweg24</h2>
      <p class="lead">Ein Familienbetrieb, entstanden aus eigener Erfahrung.</p>
      <p>Als in unserer Familie Pflege nötig wurde, haben wir erlebt, wie viele Fragen offen bleiben und wie schwer gute Hilfe zu finden ist. Deshalb haben wir Herzweg24 gegründet.</p>
      <p>Alexandra bringt über acht Jahre Erfahrung aus der Pflege mit, Elena ist Sozialpädagogin. Gemeinsam mit Ralf sind wir Ihre festen Ansprechpartner, auch außerhalb der Telefonzeiten.</p>
    </div>
    <figure class="team-photo rise"><div class="photo">{img("team-gruppe", "Alexandra, Ralf und Elena Fanderl vor dem Herzweg24-Logo", 1800, 1301)}</div><figcaption>Alexandra, Ralf und Elena Fanderl</figcaption></figure>
  </div>
</section>

<section class="section" id="kosten">
  <div class="wrap costs-grid">
    <div class="rise">
      <h2>Was kostet <span class="nowrap">24-Stunden-Pflege</span>?</h2>
      <p class="lead">Jede Situation ist anders, deshalb gibt es keinen Pauschalpreis. Nach dem Beratungsgespräch erhalten Sie ein klares Angebot.</p>
      <p class="hint"><strong>Gut zu wissen:</strong> Ab Pflegegrad 2 zahlt die Pflegekasse Pflegegeld. Viele Familien nutzen es, um einen Teil der Betreuung zu finanzieren.</p>
    </div>
    <div class="factors rise"><h3>Der Preis hängt vor allem ab von</h3>{checks(["dem Pflegeaufwand", "den Deutschkenntnissen der Betreuungskraft", "Einsätzen in der Nacht", "einem Führerschein", "der Betreuung von zwei Personen"])}<a href="#kosten">Mehr zu Kosten und Zuschüssen</a></div>
  </div>
</section>

<section class="section area">
  <div class="wrap area-box rise">
    <div><h2>Für Familien in der ganzen Oberpfalz</h2><p class="lead">Zum Beratungsgespräch kommen wir im Umkreis von etwa 50 km um Amberg zu Ihnen. Betreuungskräfte vermitteln wir in ganz Deutschland.</p></div>
    <p class="places"><strong>Unter anderem in:</strong> {PLACES}.</p>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Häufige Fragen zur <span class="nowrap">24-Stunden-Pflege</span></h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{faq_block()}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return finalize(main, F_CSS, "home", "24 Stunden Pflege Oberpfalz | Herzweg24",
                    "Liebevolle 24-Stunden-Betreuung für Ihre Angehörigen in den eigenen vier Wänden. Persönliche Beratung vor Ort in der Oberpfalz. Jetzt kostenlos anfragen.")

# ---------------------------------------------------------------- Mehrseitige Navigation
NAV = [("leistungen", "Leistungen", "leistungen.html"),
       ("kosten", "Kosten", "kosten.html"),
       ("bk", "Betreuungskräfte", "betreuungskraefte.html"),
       ("ueber", "Über uns", "ueber-uns.html")]
SUBNAV = [("ph-clock", "24-Stunden-Betreuung", "Eine Betreuungskraft zieht bei Ihnen ein", "leistungen.html#24-stunden-betreuung"),
          ("ph-calendar-check", "Kurzzeitbetreuung zuhause", "Für ein paar Wochen, z. B. nach einer OP", "leistungen.html#kurzzeitbetreuung"),
          ("ph-hand-heart", "Alltagsbegleitung", "Stundenweise Besuche und Begleitung", "leistungen.html#alltagsbegleitung")]

# Dropdown "Leistungen": Desktop per Hover, Fokus oder Klick auf den Pfeil, mobil als aufklappbare Zeile im Menü.
NAV_CSS = """
.nav-group { position: relative; display: flex; align-items: center; gap: .1rem; }
.sub-toggle { display: inline-flex; align-items: center; justify-content: center; background: none; border: 0; padding: .3rem; margin: -.3rem 0; color: var(--ink); cursor: pointer; border-radius: 8px; }
.sub-toggle .ph { font-size: .95rem; transition: transform 220ms var(--ease-out); }
.nav-group.open .sub-toggle .ph { transform: rotate(180deg); }
.main-nav .nav-top[aria-current="page"] { color: var(--red-dark); }
.subnav { position: absolute; top: calc(100% + 1.1rem); left: -1.25rem; z-index: 5; width: 22rem; background: #fff; border-radius: var(--radius); padding: .5rem;
  box-shadow: 0 0 0 1px var(--line), 0 24px 48px -24px rgb(122 53 54 / .45);
  opacity: 0; visibility: hidden; transform: translateY(-6px);
  transition: opacity 180ms var(--ease-out), transform 240ms var(--ease-out), visibility 0s linear 240ms; }
.subnav::before { content: ""; position: absolute; left: 0; right: 0; bottom: 100%; height: 1.2rem; }
.nav-group.open .subnav { opacity: 1; visibility: visible; transform: none; transition-delay: 0s; }
@media (hover: hover) and (pointer: fine) and (min-width: 901px) {
  .nav-group:hover .subnav { opacity: 1; visibility: visible; transform: none; transition-delay: 0s; }
  .nav-group:hover .sub-toggle .ph { transform: rotate(180deg); }
  .subnav a:hover { background: var(--cream); }
  .subnav a:hover .ph-arrow-right { transform: translateX(3px); }
}
.main-nav .subnav a { display: grid; grid-template-columns: 2.25rem 1fr; gap: .1rem .75rem; align-items: center; padding: .75rem .85rem; border-radius: 10px; transition: background-color 160ms var(--ease-out); }
.subnav a:not(.sub-all) > .ph { grid-row: span 2; display: grid; place-items: center; width: 2.25rem; height: 2.25rem; border-radius: 999px; background: var(--cream); color: var(--red); font-size: 1.2rem; }
.subnav strong { font-weight: 600; color: var(--ink); line-height: 1.3; }
.subnav small { font-size: .9rem; color: var(--ink-soft); line-height: 1.35; }
.main-nav .subnav a.sub-all { display: flex; justify-content: space-between; grid-template-columns: none; margin-top: .35rem; border-top: 1px solid var(--line); border-radius: 0 0 10px 10px; padding-block: .85rem .7rem; font-weight: 600; color: var(--red-dark); }
.sub-all .ph { font-size: 1.1rem; transition: transform 200ms var(--ease-out); }
.subnav a:focus-visible, .sub-toggle:focus-visible { outline: 2px solid var(--red); outline-offset: 2px; }
@media (min-width: 901px) { .main-nav .nav-top[aria-current="page"] span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .45em; } }
@media (max-width: 900px) {
  .nav-group { display: grid; grid-template-columns: 1fr auto; gap: 0; border-bottom: 1px solid var(--line); opacity: 0; transform: translateY(6px); transition: opacity 200ms var(--ease-out), transform 260ms var(--ease-out); }
  .site-header.open .nav-group { opacity: 1; transform: none; }
  .main-nav .nav-group > a.nav-top { display: flex; align-items: center; padding: 1.05rem 0; font-family: var(--display); font-weight: 600; font-size: 1.4rem; letter-spacing: -.01em; color: var(--ink); }
  .nav-top .nav-arrow { display: none; }
  .sub-toggle { width: 3rem; height: 3rem; margin: 0 -.6rem 0 0; color: var(--red); }
  .sub-toggle .ph { font-size: 1.3rem; }
  .subnav { position: static; grid-column: 1 / -1; width: auto; display: none; padding: 0 0 .9rem; background: none; box-shadow: none; border-radius: 0; opacity: 1; visibility: visible; transform: none; transition: none; }
  .subnav::before { display: none; }
  .nav-group.open .subnav { display: grid; }
  .main-nav .subnav a { padding: .55rem 0; }
  .subnav small { display: none; }
  .subnav a:not(.sub-all) > .ph { width: 2rem; height: 2rem; font-size: 1.1rem; }
  .subnav strong { font-size: 1.1rem; }
  .main-nav .subnav a.sub-all { margin-top: .25rem; padding: .75rem 0 .2rem; border-radius: 0; }
}
@media (prefers-reduced-motion: reduce) { .subnav, .sub-toggle .ph, .nav-group { transition: none !important; transform: none !important; } }
"""

NAV_JS = """<script>
(function () {
  var bar = document.querySelector('.infobar'), tb = bar && bar.querySelector('.ticker-toggle');
  if (tb) tb.addEventListener('click', function () {
    var p = bar.classList.toggle('paused');
    tb.setAttribute('aria-pressed', p); tb.setAttribute('aria-label', p ? 'Laufband fortsetzen' : 'Laufband anhalten');
    tb.querySelector('.ph').className = 'ph ' + (p ? 'ph-play' : 'ph-pause');
  });
})();
(function () {
  // gclid und UTM-Parameter beim Einstieg merken, damit das Kontaktformular sie mitsenden kann
  try { var q = new URLSearchParams(location.search), a = JSON.parse(sessionStorage.getItem('hw_attr') || '{}'), c = false;
    ['gclid', 'utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { if (q.get(k)) { a[k] = q.get(k); c = true; } });
    if (c) sessionStorage.setItem('hw_attr', JSON.stringify(a)); } catch (e) {}
  document.querySelectorAll('.nav-group').forEach(function (g) {
    var b = g.querySelector('.sub-toggle');
    function set(o) { g.classList.toggle('open', o); b.setAttribute('aria-expanded', o); }
    b.addEventListener('click', function (e) { e.stopPropagation(); set(!g.classList.contains('open')); });
    g.querySelectorAll('.subnav a').forEach(function (a) { a.addEventListener('click', function () { set(false); a.blur(); }); });
    document.addEventListener('click', function (e) { if (!g.contains(e.target)) set(false); });
    g.addEventListener('focusout', function (e) { if (!g.contains(e.relatedTarget)) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && g.classList.contains('open')) { set(false); b.focus(); } });
  });
})();
</script>
</body>"""

def nav_html(active):
    out = []
    for k, t, u in NAV:
        cur = ' aria-current="page"' if k == active else ''
        if k == "leistungen":
            subs = "".join(f'<a href="{su}"><i class="ph {ic}" aria-hidden="true"></i><strong>{st}</strong><small>{sd}</small></a>' for ic, st, sd, su in SUBNAV)
            subs += f'<a class="sub-all" href="{u}">Alle Leistungen im Vergleich<i class="ph ph-arrow-right" aria-hidden="true"></i></a>'
            out.append(f'<div class="nav-group"><a class="nav-top" href="{u}"{cur}><span>{t}</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a>'
                       f'<button class="sub-toggle" type="button" aria-expanded="false" aria-controls="subnav-leistungen" aria-label="Untermenü Leistungen"><i class="ph ph-caret-down" aria-hidden="true"></i></button>'
                       f'<div class="subnav" id="subnav-leistungen">{subs}</div></div>')
        else:
            out.append(f'<a href="{u}"{cur}><span>{t}</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a>')
    kc = ' aria-current="page"' if active == "kontakt" else ''
    out.append(f'<a href="kontakt.html" class="nav-mobile-only"{kc}><span>Kontakt</span><i class="ph ph-arrow-right nav-arrow" aria-hidden="true"></i></a>')
    return "".join(out)

FOOT_LINKS = [("Leistungen", "leistungen.html"), ("24-Stunden-Betreuung", "leistungen.html#24-stunden-betreuung"),
              ("Kurzzeitbetreuung", "leistungen.html#kurzzeitbetreuung"), ("Alltagsbegleitung", "leistungen.html#alltagsbegleitung"),
              ("Kosten", "kosten.html"), ("Betreuungskräfte", "betreuungskraefte.html"), ("Über uns", "ueber-uns.html"), ("Kontakt", "kontakt.html")]

def finalize(main, css, active, title, desc):
    item = f'<span class="ticker-item"><i class="ph ph-info" aria-hidden="true"></i><span>{INFO}</span></span>'
    item_hidden = item.replace('<a ', '<a tabindex="-1" ')
    info = (f'<div class="infobar" role="region" aria-label="Aktuelle Information"><div class="ticker">'
            f'<div class="ticker-track"><div class="ticker-group">{item * 3}</div><div class="ticker-group" aria-hidden="true">{item_hidden * 3}</div></div></div>'
            f'<button class="ticker-toggle" type="button" aria-pressed="false" aria-label="Laufband anhalten"><i class="ph ph-pause" aria-hidden="true"></i></button></div>\n')
    html = HEAD.format(css=css + NAV_CSS, body="v-a v-final") + info + HEADER + main + FOOTER
    links = nav_html(active)
    html = re.sub(r'(<nav class="main-nav" id="nav" aria-label="Hauptnavigation">\s*)(.*?)(\s*<div class="nav-extra">)', lambda m: m.group(1) + links + m.group(3), html, count=1, flags=re.S)
    html = html.replace("</body>", NAV_JS, 1)
    flinks = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in FOOT_LINKS)
    html = re.sub(r'(<h3>Seiten</h3><ul>)(.*?)(</ul>)', lambda m: m.group(1) + flinks + m.group(3), html, count=1, flags=re.S)
    html = html.replace('class="brand" href="#top"', 'class="brand" href="startseite.html"')
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1)
    html = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', html, count=1)
    return html

# ---------------------------------------------------------------- Leistungen
L_CSS = F_CSS + """
.main-nav > a[aria-current="page"] { color: var(--red-dark); }
@media (min-width: 901px) { .main-nav > a[aria-current="page"] span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .45em; } }
.page-hero { background: var(--cream); padding-block: clamp(3.5rem, 2.5rem + 4vw, 6rem) clamp(4.5rem, 3rem + 5vw, 8rem); }
.page-hero h1 { max-width: 19ch; font-size: clamp(2.2rem, 1.4rem + 2.6vw, 3.5rem); }
.page-hero .lead { margin-top: 1.25rem; max-width: 48ch; color: #4f4744; }
.offer-cards { list-style: none; margin: clamp(2.5rem, 4vw, 3.5rem) 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1.25rem; }
.offer-cards a { display: flex; flex-direction: column; height: 100%; background: #fff; border-radius: var(--radius); padding: clamp(1.5rem, 2.5vw, 2rem); text-decoration: none; color: var(--ink); box-shadow: 0 10px 30px -22px rgb(122 53 54 / .45); transition: transform 220ms var(--ease-out), box-shadow 220ms var(--ease-out); }
.offer-cards .ph-ico { font-size: 2rem; color: var(--red); margin-bottom: 1rem; }
.offer-cards h2 { font-size: 1.35rem; margin-bottom: .2rem; }
.offer-cards .scope { font-weight: 600; color: var(--red-dark); font-size: 1rem; margin-bottom: .75rem; }
.offer-cards p { color: var(--ink-soft); font-size: 1.02rem; }
.offer-cards .more { margin-top: auto; padding-top: 1.25rem; display: inline-flex; align-items: center; gap: .4rem; font-weight: 600; color: var(--red-dark); }
.offer-cards .more .ph { transition: transform 220ms var(--ease-out); }
@media (hover: hover) and (pointer: fine) { .offer-cards a:hover { transform: translateY(-3px); box-shadow: 0 18px 40px -24px rgb(122 53 54 / .5); } .offer-cards a:hover .more .ph { transform: translateX(3px); } }
.offer-cards a:active { transform: scale(.99); }
.eyebrow { display: inline-block; font-weight: 600; color: var(--red-dark); margin-bottom: .9rem; }
.eyebrow.light { color: rgb(255 255 255 / .85); }
.compare-sec { padding-bottom: 0; }
.compare-m { display: none; list-style: none; margin: 2rem 0 0; padding: 0; gap: .9rem; }
.compare-m li { background: #fff; border: 1px solid var(--line); border-radius: var(--radius); padding: 1.25rem 1.3rem; }
.compare-m .m-head { display: flex; align-items: center; justify-content: space-between; font-family: var(--display); font-weight: 700; font-size: 1.2rem; color: var(--ink); text-decoration: none; padding-bottom: .8rem; border-bottom: 1px solid var(--line); }
.compare-m .m-head .ph { color: var(--red); }
.compare-m dl { margin: 0; }
.compare-m dl div { display: grid; grid-template-columns: 7.5rem 1fr; gap: .75rem; padding: .7rem 0; }
.compare-m dl div + div { border-top: 1px solid var(--line); }
.compare-m dt { font-weight: 600; font-size: .95rem; }
.compare-m dd { margin: 0; color: var(--ink-soft); font-size: .98rem; }
.jump { display: flex; flex-wrap: wrap; gap: .6rem; margin-top: 2rem; }
.jump a { display: inline-flex; align-items: center; gap: .45rem; padding: .65rem 1.05rem; border-radius: 999px; background: #fff; color: var(--ink); text-decoration: none; font-weight: 600; font-size: 1rem; border: 1px solid var(--line); transition: border-color 200ms var(--ease-out), transform 160ms var(--ease-out); }
.jump a .ph { color: var(--red); transition: transform 220ms var(--ease-out); }
@media (hover: hover) and (pointer: fine) { .jump a:hover { border-color: var(--red); } .jump a:hover .ph { transform: translateX(3px); } }
.jump a:active { transform: scale(.97); }
.page-split .hero-copy h1 { max-width: 15ch; }
::selection { background: var(--red); color: #fff; }
.compare-head { max-width: 44rem; }
.compare-head .lead { margin-top: 1rem; }
.compare { margin-top: 2.5rem; border: 1px solid var(--line); border-radius: var(--radius); overflow: hidden; background: #fff; }
.compare table { width: 100%; border-collapse: collapse; font-size: 1.02rem; }
.compare th, .compare td { text-align: left; vertical-align: top; padding: 1.1rem 1.4rem; border-top: 1px solid var(--line); }
.compare thead th { border-top: 0; background: var(--cream); font-family: var(--display); font-size: 1.1rem; }
.compare thead th a { display: inline-flex; align-items: center; gap: .4rem; color: var(--ink); text-decoration: none; }
.compare thead th a .ph { color: var(--red); font-size: 1rem; transition: transform 220ms var(--ease-out); }
@media (hover: hover) and (pointer: fine) { .compare thead th a:hover { color: var(--red-dark); } .compare thead th a:hover .ph { transform: translateX(3px); } }
.compare thead td { border-top: 0; background: var(--cream); }
.compare tbody th { font-weight: 600; width: 18%; color: var(--ink); }
.compare td { color: var(--ink-soft); }
.full .eyebrow { margin-bottom: .6rem; }
.sub-head { margin-top: clamp(3rem, 5vw, 4.5rem); font-size: clamp(1.4rem, 1.2rem + .8vw, 1.8rem); }
.task-grid { list-style: none; margin: 1.75rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.25rem; }
.task-grid.three { grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top: clamp(2.5rem, 4vw, 3.5rem); }
.task-grid li { border-top: 1px solid var(--line); padding-top: 1.4rem; }
.everyday .task-grid li { border-top-color: rgb(36 31 30 / .14); }
.everyday .info-card.white { background: #fff; border-color: transparent; }
.task-grid .ph { font-size: 1.8rem; color: var(--red); }
.task-grid h3 { font-size: 1.15rem; margin: .8rem 0 .4rem; }
.task-grid p { color: var(--ink-soft); font-size: 1rem; }
.task-note { display: flex; gap: .75rem; align-items: flex-start; margin-top: 1.25rem; color: var(--ink-soft); font-size: 1rem; max-width: 62rem; }
.task-note .ph { color: var(--red); font-size: 1.45rem; flex-shrink: 0; }
.task-note strong { color: var(--ink); }
.two-col { margin-top: clamp(2.5rem, 4vw, 3.5rem); display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
.info-card { border: 1px solid var(--line); border-radius: var(--radius); padding: clamp(1.6rem, 3vw, 2.25rem); }
.info-card h3 { display: flex; align-items: center; gap: .55rem; font-size: 1.25rem; margin-bottom: .8rem; }
.info-card h3 .ph { color: var(--red); font-size: 1.5rem; }
.info-card > p { color: var(--ink-soft); }
.info-card .check-list { margin-top: 1rem; }
.info-card .small, .small { font-size: .95rem; color: var(--ink-soft); margin-top: 1rem; }
.chip-list { list-style: none; display: flex; flex-wrap: wrap; gap: .5rem; padding: 0; margin: 1rem 0 0; }
.chip-list li { background: var(--cream); border-radius: 999px; padding: .45rem .95rem; font-size: .95rem; color: var(--ink); }
.money { margin-top: clamp(2.5rem, 4vw, 3.5rem); display: grid; grid-template-columns: 1.4fr 1fr; gap: clamp(1.5rem, 4vw, 3.5rem); align-items: center; background: var(--cream); border-radius: var(--radius); padding: clamp(1.75rem, 4vw, 3rem); }
.money h3 { font-size: clamp(1.4rem, 1.2rem + .8vw, 1.8rem); margin-bottom: .9rem; }
.money p { color: var(--ink-soft); }
.money p + p { margin-top: .9rem; }
.money strong { color: var(--ink); }
.pg-box { background: #fff; border-radius: var(--radius); padding: 1.5rem 1.6rem; }
.pg-title { font-weight: 600; margin-bottom: .6rem; }
.pg-box ul { list-style: none; margin: 0; padding: 0; }
.pg-box li { display: flex; justify-content: space-between; padding: .6rem 0; border-top: 1px solid var(--line); font-variant-numeric: tabular-nums; }
.pg-box li strong { color: var(--red-dark); }
.pg-src { margin-top: .6rem; font-size: .85rem; color: var(--ink-soft); }
.short-cases { list-style: none; margin: 0 0 1.5rem; padding: 0; display: grid; gap: .9rem; }
.short-cases li { color: rgb(255 255 255 / .92); }
.short-cases strong { color: #fff; }
.short-copy .short-money { font-size: .98rem; margin: 0 0 1.75rem; padding: 1rem 1.2rem; background: rgb(0 0 0 / .12); border-radius: 12px; }
.short-copy .short-money strong { color: #fff; }
.short-band .short-copy h2 { max-width: 16ch; }
.everyday .everyday-grid { align-items: center; }
.everyday-copy p + p { margin-top: 1rem; }
.consult { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 6vw, 6rem); align-items: center; }
.consult .photo { aspect-ratio: 3 / 2; }
.consult .lead { margin: 1rem 0; }
.consult .hero-actions { margin-top: 2rem; }
.full-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 6vw, 6rem); align-items: center; }
.full-grid .lead { margin-top: 1rem; }
.full-grid p + p { margin-top: 1rem; }
.full-grid .lead + .lead, .everyday-copy .lead + .lead { margin-top: 1rem; }
.full-grid .photo { aspect-ratio: 4 / 3; }
.full-grid .hero-actions { margin-top: 2rem; }
.full-details { margin-top: clamp(2.5rem, 4vw, 3.5rem); }
.full-details .svc-layout > div h3 { display: flex; align-items: center; gap: .55rem; }
.full-details .svc-layout > div h3 .ph { color: var(--red); font-size: 1.5rem; }
.note-row { margin-top: 1.5rem; display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
.note-row p { display: flex; gap: .75rem; align-items: flex-start; background: var(--cream); border-radius: var(--radius); padding: 1.2rem 1.4rem; color: var(--ink-soft); font-size: 1rem; margin: 0; }
.note-row .ph { color: var(--red); font-size: 1.45rem; flex-shrink: 0; }
.note-row strong { color: var(--ink); }
.short-copy .short-steps { margin: 0 0 2rem; color: rgb(255 255 255 / .92); }
@media (max-width: 960px) {
  .offer-cards, .full-grid, .note-row { grid-template-columns: 1fr; }
  .task-grid, .task-grid.three, .two-col, .money, .consult { grid-template-columns: 1fr; }
  .compare { display: none; }
  .compare-m { display: grid; }
  .full-grid .photo { order: -1; }
}
@media (prefers-reduced-motion: reduce) { .offer-cards a, .offer-cards .more .ph { transition: none; } }
"""

def leistungen():
    offers = [("24-stunden-betreuung", "ph-clock", "24-Stunden-Betreuung", "Rund um die Uhr", "Eine Betreuungskraft zieht bei Ihren Angehörigen ein und ist im Alltag immer da."),
              ("kurzzeitbetreuung", "ph-calendar-check", "Kurzzeitbetreuung zuhause", "Für einen begrenzten Zeitraum", "Wie die 24-Stunden-Betreuung, aber befristet. Zum Beispiel nach einer OP oder für Ihre Auszeit."),
              ("alltagsbegleitung", "ph-hand-heart", "Alltagsbegleitung", "Stundenweise Besuche", "Für Menschen, die noch gut allein zurechtkommen, aber Gesellschaft und Begleitung brauchen.")]
    jump = "".join(f'<a href="#{a}">{t}<i class="ph ph-arrow-right" aria-hidden="true"></i></a>' for a, ic, t, sc, d in offers)
    cards = "".join(f'<li class="r"><a href="#{a}"><i class="ph {ic} ph-ico" aria-hidden="true"></i><h2>{t}</h2><p class="scope">{sc}</p><p>{d}</p><span class="more">Mehr erfahren<i class="ph ph-arrow-right" aria-hidden="true"></i></span></a></li>' for a, ic, t, sc, d in offers)
    cmp_rows = [("Umfang", "Rund um die Uhr im Haushalt", "Rund um die Uhr im Haushalt", "Einzelne Stunden, nach Absprache"),
                ("Wohnt mit im Haus", "Ja", "Ja", "Nein"),
                ("Dauer", "Unbefristet", "Befristet, z. B. acht Wochen", "Regelmäßig oder bei Bedarf"),
                ("Passt, wenn", "Ihr Angehöriger dauerhaft nicht mehr allein leben kann, auch bei Demenz", "eine Übergangszeit zu überbrücken ist oder Sie selbst eine Pause brauchen", "Ihr Angehöriger noch selbstständig ist, aber nicht mehr alles allein schafft"),
                ("Pflegekasse", "Pflegegeld ab Pflegegrad 2", "Pflegegeld ab Pflegegrad 2, evtl. Verhinderungspflege", "Entlastungsbetrag ab Pflegegrad 1")]
    heads = ["24-Stunden-Betreuung", "Kurzzeitbetreuung zuhause", "Alltagsbegleitung"]
    anchors = ["24-stunden-betreuung", "kurzzeitbetreuung", "alltagsbegleitung"]
    thead = '<tr><td></td>' + "".join(f'<th scope="col"><a href="#{an}">{h}<i class="ph ph-arrow-right" aria-hidden="true"></i></a></th>' for h, an in zip(heads, anchors)) + '</tr>'
    mcards = "".join(f'<li><a class="m-head" href="#{an}">{h}<i class="ph ph-arrow-right" aria-hidden="true"></i></a><dl>' + "".join(f'<div><dt>{r[0]}</dt><dd>{r[i + 1]}</dd></div>' for r in cmp_rows) + '</dl></li>' for i, (h, an) in enumerate(zip(heads, anchors)))
    tbody = "".join('<tr><th scope="row">' + r[0] + '</th>' + "".join(f'<td data-label="{h}">{c}</td>' for h, c in zip(heads, r[1:])) + '</tr>' for r in cmp_rows)
    tasks = [("ph-cooking-pot", "Haushalt und Versorgung", "Kochen, Wäsche, Ordnung halten und die Einkäufe erledigen. So läuft der Haushalt weiter wie gewohnt."),
             ("ph-hand-heart", "Grundpflege", "Hilfe beim Waschen, Anziehen und beim Toilettengang, auch bei höherem Pflegegrad. Würdevoll und im eigenen Tempo."),
             ("ph-person-simple-walk", "Gesellschaft und Tagesstruktur", "Gespräche, Spaziergänge und ein fester Rhythmus aus Mahlzeiten, Ruhe und Beschäftigung geben Halt."),
             ("ph-brain", "Betreuung bei Demenz", "Menschen mit Demenz brauchen Orientierung und jemanden, der auch nachts im Haus ist. Genau das leistet eine Betreuungskraft.")]
    task_html = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{d}</p></li>' for ic, t, d in tasks)
    pg = [("2", "347"), ("3", "599"), ("4", "800"), ("5", "990")]
    pg_html = "".join(f'<li><span>Pflegegrad {g}</span><strong>{v} €</strong></li>' for g, v in pg)
    lfaq = [("Was ist der Unterschied zwischen Kurzzeitbetreuung zuhause und Kurzzeitpflege?", "Kurzzeitpflege ist eine Leistung der Pflegekasse in einer Pflegeeinrichtung, Ihr Angehöriger zieht dafür vorübergehend aus. Bei der Kurzzeitbetreuung zuhause bleibt er in seiner Wohnung und eine Betreuungskraft zieht für diese Zeit bei ihm ein."),
            ("Arbeitet die Betreuungskraft mit dem Pflegedienst zusammen?", "Ja, das ergänzt sich gut. Der ambulante Pflegedienst übernimmt die Behandlungspflege wie Spritzen oder Verbandswechsel, die Betreuungskraft kümmert sich um Alltag und Grundpflege."),
            ("Kann ich die Alltagsbegleitung über die Pflegekasse abrechnen?", "Ja. Wir sind als Angebot zur Unterstützung im Alltag zugelassen. Die Kosten können über den Entlastungsbetrag laufen, den es ab Pflegegrad 1 gibt. Das sind 2026 bis zu 131 Euro im Monat."),
            ("Was passiert mit nicht genutztem Entlastungsbetrag?", "Er verfällt nicht sofort. Nicht genutzte Beträge eines Jahres können noch bis zum 30. Juni des Folgejahres eingesetzt werden."),
            ("Können wir mit Alltagsbegleitung starten und später wechseln?", "Natürlich. Wenn mehr Unterstützung nötig wird, sprechen wir gemeinsam über eine Kurzzeit- oder 24-Stunden-Betreuung. Sie haben dann weiter dieselben Ansprechpartner."),
            ("Wie läuft das Beratungsgespräch ab?", "Im Umkreis von etwa 50 km um Amberg kommen wir zu Ihnen nach Hause, sonst beraten wir Sie am Telefon. Wir lernen Ihren Angehörigen kennen, schauen uns die Situation an und sagen Ihnen ehrlich, welche Unterstützung sinnvoll ist. Erst danach entscheiden Sie."),
            ("Welche Leistung ist die richtige für uns?", "Das finden wir am besten gemeinsam heraus. Rufen Sie uns an, erzählen Sie kurz von Ihrer Situation, und wir sagen Ihnen ehrlich, was wir empfehlen würden.")]
    lfaq_html = '<div class="faq-list">' + "".join(f'<details><summary>{q}<i class="ph ph-caret-down" aria-hidden="true"></i></summary><p class="answer">{a}</p></details>' for q, a in lfaq) + "</div>"
    main = f"""
<section class="hero page-split">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Betreuung zuhause, <span class="accent">so wie Ihre Familie sie braucht</span></h1>
      <p class="lead rise">Rund um die Uhr, für ein paar Wochen oder stundenweise. Hier finden Sie alles zu unseren drei Leistungen, damit Sie in Ruhe vergleichen können.</p>
      <nav class="jump rise" aria-label="Leistungen auf dieser Seite">{jump}</nav>
    </div>
    <div class="hero-media rise">{img("beratung-tisch", "Mutter und Tochter besprechen Unterlagen am Küchentisch", 1800, 1200, eager=True)}</div>
  </div>
</section>

<section class="section compare-sec" aria-labelledby="vergleich">
  <div class="wrap">
    <div class="rise compare-head"><h2 id="vergleich">Welche Unterstützung passt zu Ihnen?</h2><p class="lead">Die drei Leistungen im direkten Vergleich. Unsicher? Im Beratungsgespräch finden wir es gemeinsam heraus.</p></div>
    <div class="compare rise"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div>
    <ul class="compare-m" data-group>{mcards}</ul>
  </div>
</section>

<section class="section full" id="24-stunden-betreuung">
  <div class="wrap">
    <div class="full-grid">
      <div class="rise">
        <h2><span class="nowrap">24-Stunden-Betreuung</span> zuhause</h2>
        <p class="lead">Ihr Angehöriger bleibt in seinem Zuhause, mit seinen Möbeln, seinen Nachbarn und seinem Tagesablauf. Eine Betreuungskraft zieht bei ihm ein und ist da, wenn sie gebraucht wird.</p>
        <p class="lead">Die Betreuungskraft hat ein eigenes Zimmer, geregelte Pausen und freie Zeit. Nach 2 bis 3 Monaten wechselt sie in der Regel mit einer Kollegin oder einem Kollegen. Jeden Wechsel planen und begleiten wir persönlich, damit Ihr Angehöriger nicht ohne Betreuung ist.</p>
      </div>
      <div class="photo rise">{img("leistung-24h-kaffee", "Betreuerin und ältere Dame trinken zusammen Kaffee am Küchentisch", 1800, 1350)}</div>
    </div>

    <h3 class="sub-head rise">Das übernimmt die Betreuungskraft</h3>
    <ul class="task-grid" data-group>{task_html}</ul>
    <p class="task-note rise"><i class="ph ph-first-aid" aria-hidden="true"></i><span><strong>Nicht dazu gehört die Behandlungspflege</strong>, also zum Beispiel Spritzen, Verbandswechsel oder das Stellen von Medikamenten nach ärztlicher Anordnung. Das bleibt Aufgabe Ihres ambulanten Pflegedienstes.</span></p>

    <div class="two-col">
      <div class="info-card rise">
        <h3><i class="ph ph-users-three" aria-hidden="true"></i>Wer zu Ihnen kommt</h3>
        <p>Unsere Betreuungskräfte kommen überwiegend aus Polen und Osteuropa. Sie arbeiten über feste Partneragenturen mit A1-Bescheinigung und sind in ihrem Heimatland sozialversichert. Das ist legal und sauber geregelt.</p>
        {checks(["Ihre Wünsche zu Deutschkenntnissen, Führerschein oder Nichtraucher berücksichtigen wir", "Passt es menschlich nicht, tauschen wir zeitnah aus", "Wir bleiben die ganze Zeit Ihr Ansprechpartner"])}
        <a class="more-link" href="betreuungskraefte.html">Mehr über unsere Betreuungskräfte<i class="ph ph-arrow-right" aria-hidden="true"></i></a>
      </div>
      <div class="info-card rise">
        <h3><i class="ph ph-house" aria-hidden="true"></i>Das brauchen Sie zuhause</h3>
        <p>Damit sich die Betreuungskraft wohlfühlt und gut arbeiten kann, braucht es nur wenig:</p>
        {checks(["Ein eigenes, möbliertes Zimmer", "Einen Internetzugang, damit sie Kontakt zur Familie halten kann", "Die Mitbenutzung von Bad und Küche"])}
        <p class="small">Die Betreuungskraft kann in der Regel 5 bis 10 Tagen nach dem Beratungsgespräch anreisen, oder zu Ihrem Wunschtermin.</p>
      </div>
    </div>

    <div class="money rise">
      <div>
        <h3>Was kostet die <span class="nowrap">24-Stunden-Betreuung</span>?</h3>
        <p>Einen Pauschalpreis gibt es nicht, weil jede Situation anders ist. Der Preis hängt vor allem vom Pflegeaufwand, den Deutschkenntnissen, Einsätzen in der Nacht, einem Führerschein und davon ab, ob zwei Personen betreut werden. Nach dem Beratungsgespräch bekommen Sie ein klares Angebot.</p>
        <p>Einen Teil können Sie über das <strong>Pflegegeld</strong> finanzieren, das die Pflegekasse ab Pflegegrad 2 monatlich auszahlt.</p>
        <a class="more-link" href="kosten.html">Alles zu Kosten und Zuschüssen<i class="ph ph-arrow-right" aria-hidden="true"></i></a>
      </div>
      <div class="pg-box"><p class="pg-title">Pflegegeld 2026 pro Monat</p><ul>{pg_html}</ul><p class="pg-src">Quelle: Bundesgesundheitsministerium</p></div>
    </div>
  </div>
</section>

<section class="short-band" id="kurzzeitbetreuung">
  <div class="short-grid rise">
    <div class="photo">{img("leistung-kurzzeit", "Betreuerin legt einem älteren Herrn im Rollstuhl lächelnd die Hand auf die Schulter", 1800, 1350)}</div>
    <div class="short-copy">
      <h2>Kurzzeitbetreuung zuhause</h2>
      <p>Manchmal braucht es Hilfe nur für eine bestimmte Zeit. Dann zieht eine Betreuungskraft für einige Wochen bei Ihrem Angehörigen ein, mit denselben Aufgaben wie bei der 24-Stunden-Betreuung. Anders als bei der Kurzzeitpflege im Heim muss niemand umziehen.</p>
      <ul class="short-cases">
        <li><strong>Nach Krankenhaus oder OP.</strong> Bis Ihr Angehöriger wieder auf den Beinen ist. Steht der Entlassungstermin fest, planen wir darauf hin.</li>
        <li><strong>Wenn Sie eine Auszeit brauchen.</strong> Urlaub, eigene Krankheit oder einfach Erholung: Ihr Angehöriger ist in dieser Zeit gut versorgt.</li>
        <li><strong>Bis ein Heimplatz frei wird.</strong> Die Wartezeit lässt sich zuhause überbrücken, ohne Notlösung.</li>
      </ul>
      <p class="short-money"><strong>Zuschüsse:</strong> Neben dem Pflegegeld kann die Verhinderungspflege greifen, wenn Sie als pflegende Angehörige verhindert sind. Dafür gibt es ab Pflegegrad 2 einen gemeinsamen Jahresbetrag mit der Kurzzeitpflege von bis zu 3.539 Euro. Was in Ihrem Fall möglich ist, klärt Ihre Pflegekasse.</p>
      {btn_form("btn-light")}
    </div>
  </div>
</section>

<section class="section everyday" id="alltagsbegleitung">
  <div class="wrap">
    <div class="everyday-grid">
      <div class="everyday-copy rise">
        <h2>Alltagsbegleitung mit Kassenzulassung</h2>
        <p class="lead">Für Menschen, die noch gut zuhause zurechtkommen, denen aber Gesellschaft, Begleitung oder ein wenig Hilfe fehlt. Unsere Alltagsbegleiter kommen stundenweise und regelmäßig vorbei.</p>
        <p class="lead">Das tut nicht nur Ihrem Angehörigen gut. Auch Sie als Familie werden entlastet und wissen, dass jemand nach dem Rechten schaut.</p>
      </div>
      <div class="everyday-media rise"><div class="photo">{img("leistung-alltag-spaziergang", "Alltagsbegleiterin und Seniorin gehen Arm in Arm spazieren", 1800, 1350)}</div></div>
    </div>
    <ul class="task-grid three" data-group>
      <li class="r"><i class="ph ph-chat-circle-text" aria-hidden="true"></i><h3>Gesellschaft</h3><p>Gespräche, gemeinsame Spaziergänge, Spiele oder einfach Zeit miteinander. Gegen Einsamkeit im Alltag.</p></li>
      <li class="r"><i class="ph ph-car-profile" aria-hidden="true"></i><h3>Begleitung</h3><p>Zum Arzt, zum Einkaufen oder zu Besorgungen. Mit jemandem an der Seite, der Zeit hat.</p></li>
      <li class="r"><i class="ph ph-heart" aria-hidden="true"></i><h3>Entlastung</h3><p>Pflegende Angehörige bekommen regelmäßig freie Stunden für sich, Termine oder Erholung.</p></li>
    </ul>
    <div class="two-col">
      <div class="info-card white rise">
        <h3><i class="ph ph-shield-check" aria-hidden="true"></i>So zahlt die Pflegekasse</h3>
        <p>Wir sind als Angebot zur Unterstützung im Alltag zugelassen. Die Kosten können deshalb über den <strong>Entlastungsbetrag</strong> laufen. Den gibt es schon ab Pflegegrad 1, 2026 sind es bis zu <strong>131 Euro im Monat</strong>.</p>
        <p class="small">Nicht genutzte Beträge verfallen nicht sofort. Sie können noch bis zum 30. Juni des Folgejahres eingesetzt werden.</p>
      </div>
      <div class="info-card white rise">
        <h3><i class="ph ph-map-pin" aria-hidden="true"></i>Hier sind wir unterwegs</h3>
        <p>Alltagsbegleitung bieten wir aktuell in diesen Gebieten an:</p>
        <ul class="chip-list">{"".join(f"<li>{r}</li>" for r in ALLTAG_REGIONEN)}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Fragen zu unseren Leistungen</h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{lfaq_html}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return finalize(main, L_CSS, "leistungen", "Leistungen: 24-Stunden-Betreuung, Kurzzeitbetreuung, Alltagsbegleitung | Herzweg24",
                    "24-Stunden-Betreuung, Kurzzeitbetreuung zuhause und Alltagsbegleitung mit Kassenzulassung in der Oberpfalz. Mit Vergleich, Aufgaben, Kosten und Zuschüssen.")


# ---------------------------------------------------------------- Kosten
# PREIS_AB ist eine Schätzung (Marktspanne laut Verbraucherzentrale 2.800 bis 3.500 Euro), mit Herzweg24 abstimmen.
PREIS_AB = 2800

def eur(n):
    return f"{n:,.0f}".replace(",", ".") + " €"

K_CSS = L_CSS + """
.price-grid { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.price-card { background: var(--cream); border-radius: var(--radius); padding: clamp(2rem, 4vw, 3rem); }
.price-card .from { font-weight: 600; color: var(--red-dark); }
.price-card .amount { display: block; white-space: nowrap; font-family: var(--display); font-weight: 700; font-size: clamp(2.4rem, 1.6rem + 3vw, 4rem); line-height: 1; letter-spacing: -.03em; margin: .35rem 0 .5rem; font-variant-numeric: tabular-nums; }
.price-card .per { font-size: 1.1rem; color: var(--ink); }
.price-card p.note { margin-top: 1.25rem; padding-top: 1.25rem; border-top: 1px solid rgb(36 31 30 / .12); color: var(--ink-soft); font-size: 1rem; }
.price-card .hero-actions { margin-top: 1.75rem; }
.factor-list { list-style: none; margin: 1.75rem 0 0; padding: 0; display: grid; gap: 1.4rem; }
.factor-list li { display: grid; grid-template-columns: 2.5rem 1fr; gap: .2rem 1rem; }
.factor-list .ph { grid-row: span 2; font-size: 1.6rem; color: var(--red); margin-top: .1rem; }
.factor-list strong { font-weight: 600; font-size: 1.1rem; }
.factor-list span { color: var(--ink-soft); font-size: 1rem; }
.aid-head { max-width: 46rem; }
.aid-head .lead { margin-top: 1rem; }
.aid-list { list-style: none; margin: clamp(2.5rem, 4vw, 3.5rem) 0 0; padding: 0; }
.aid-list > li { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr); gap: clamp(1.5rem, 5vw, 5rem); padding: clamp(1.75rem, 3vw, 2.5rem) 0; border-top: 1px solid var(--line); }
.aid-list .fig { font-family: var(--display); font-weight: 700; font-size: clamp(2rem, 1.5rem + 2vw, 3rem); line-height: 1.05; letter-spacing: -.02em; color: var(--red-dark); font-variant-numeric: tabular-nums; }
.aid-list .fig small { display: block; font-family: var(--font); font-size: 1rem; font-weight: 600; letter-spacing: 0; color: var(--ink); margin-top: .5rem; }
.aid-list h3 { font-size: 1.3rem; margin-bottom: .5rem; }
.aid-list p { color: var(--ink-soft); }
.aid-list p + p { margin-top: .75rem; }
.aid-list .pg-inline { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1rem; list-style: none; padding: 0; }
.aid-list .pg-inline li { background: var(--cream); border-radius: 999px; padding: .4rem .9rem; font-size: .95rem; font-variant-numeric: tabular-nums; }
.aid-list .pg-inline strong { color: var(--red-dark); }
.calc-band { padding-top: clamp(4.5rem, 3rem + 5vw, 8rem); padding-bottom: clamp(4.5rem, 3rem + 5vw, 8rem); padding-inline: clamp(0rem, 2vw, 1.25rem); }
.calc-grid { max-width: 1400px; margin-inline: auto; background: var(--red); color: #fff; border-radius: var(--radius); display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 5vw, 5rem); align-items: center; padding: clamp(2.5rem, 6vw, 5.5rem) clamp(1.5rem, 6vw, 6rem); }
.calc-grid h2 { color: #fff; }
.calc-copy p { color: rgb(255 255 255 / .92); margin-top: 1rem; max-width: 46ch; }
.ledger { background: #fff; color: var(--ink); border-radius: var(--radius); padding: clamp(1.5rem, 3vw, 2.25rem); box-shadow: 0 24px 50px -30px rgb(40 10 10 / .55); }
.ledger-title { font-weight: 600; margin-bottom: .75rem; }
.ledger dl { margin: 0; }
.ledger dl div { display: flex; justify-content: space-between; gap: 1rem; padding: .8rem 0; border-top: 1px solid var(--line); font-variant-numeric: tabular-nums; }
.ledger dt { color: var(--ink-soft); }
.ledger dd { margin: 0; font-weight: 600; white-space: nowrap; }
.ledger dd.minus { color: var(--ink); }
.ledger .total { border-top: 2px solid var(--ink); }
.ledger .total dt { color: var(--ink); font-weight: 600; }
.ledger .total dd { font-size: 1.35rem; color: var(--red-dark); }
.ledger .small { margin-top: .9rem; }
.incl .two-col { margin-top: 0; }
.incl h2 { margin-bottom: clamp(2rem, 3vw, 2.75rem); max-width: 22ch; }
.alltag-cost { margin-top: 1.25rem; display: flex; gap: 1rem; align-items: flex-start; background: var(--cream); border-radius: var(--radius); padding: 1.4rem 1.6rem; }
.alltag-cost .ph { font-size: 1.6rem; color: var(--red); flex-shrink: 0; }
.alltag-cost p { color: var(--ink-soft); }
.alltag-cost strong { color: var(--ink); }
.alltag-cost a { font-weight: 600; }
@media (max-width: 960px) {
  .price-grid, .aid-list > li, .calc-grid { grid-template-columns: 1fr; }
  .aid-list > li { gap: .75rem; }
  .calc-band { padding-inline: 0; }
  .calc-grid { border-radius: 0; }
}
"""

def kosten():
    pg = [("2", 347), ("3", 599), ("4", 800), ("5", 990)]
    factors = [("ph-hand-heart", "Der Pflegeaufwand", "Wie viel Unterstützung im Alltag und bei der Grundpflege nötig ist."),
               ("ph-translate", "Die Deutschkenntnisse", "Gute Deutschkenntnisse sind gefragt und kosten etwas mehr."),
               ("ph-bed", "Einsätze in der Nacht", "Ob Ihr Angehöriger auch nachts regelmäßig Hilfe braucht."),
               ("ph-car-profile", "Ein Führerschein", "Wenn die Betreuungskraft fahren soll, zum Beispiel zum Arzt."),
               ("ph-users-three", "Zwei Personen", "Wenn ein Ehepaar gemeinsam betreut wird.")]
    factor_html = "".join(f'<li><i class="ph {ic}" aria-hidden="true"></i><strong>{t}</strong><span>{d}</span></li>' for ic, t, d in factors)
    pg_html = "".join(f'<li>Pflegegrad {g}: <strong>{eur(v)}</strong></li>' for g, v in pg)
    beispiel_pg = 599
    steuer_monat = round(min(PREIS_AB * 12 * 0.2, 4000) / 12)
    nach_pg = PREIS_AB - beispiel_pg
    effektiv = nach_pg - steuer_monat
    kfaq = [("Gibt es einen Pauschalpreis?", "Nein. Jede Situation ist anders, deshalb rechnen wir nicht pauschal ab. Nach dem Beratungsgespräch bekommen Sie ein schriftliches Angebot, in dem alle Kosten stehen."),
            ("Was kostet das Beratungsgespräch?", "Das Erstgespräch mit uns ist kostenlos und unverbindlich. Sie entscheiden erst danach, ob und wie es weitergeht."),
            ("Zahlt die Pflegekasse die 24-Stunden-Betreuung direkt?", "Nein, nicht direkt. Die Pflegekasse zahlt das Pflegegeld ab Pflegegrad 2 an Ihren Angehörigen aus. Dieses Geld können Sie für die Betreuung einsetzen."),
            ("Kommen noch weitere Kosten dazu?", "Sie stellen ein eigenes Zimmer, einen Internetzugang und die Mitbenutzung von Bad und Küche. Alle weiteren Posten sehen Sie vorab im Angebot."),
            ("Kann ich die Kosten von der Steuer absetzen?", "In vielen Fällen ja. Für Betreuung im Haushalt gibt es eine Steuerermäßigung von 20 Prozent der Kosten, höchstens 4.000 Euro im Jahr. Voraussetzung sind eine Rechnung und eine Überweisung. Was in Ihrem Fall gilt, klärt am besten Ihr Steuerberater."),
            ("Was kostet die Alltagsbegleitung?", "Die Alltagsbegleitung rechnen wir stundenweise ab. Weil wir als Angebot zur Unterstützung im Alltag zugelassen sind, können die Kosten über den Entlastungsbetrag der Pflegekasse laufen, das sind 2026 bis zu 131 Euro im Monat ab Pflegegrad 1.")]
    kfaq_html = '<div class="faq-list">' + "".join(f'<details><summary>{q}<i class="ph ph-caret-down" aria-hidden="true"></i></summary><p class="answer">{a}</p></details>' for q, a in kfaq) + "</div>"
    main = f"""
<section class="hero page-split">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Was kostet <span class="accent nowrap">24-Stunden-Pflege</span>?</h1>
      <p class="lead rise">Ehrlich und verständlich: womit Sie rechnen können, welche Zuschüsse es gibt und was am Ende wirklich bleibt.</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
    <div class="hero-media rise">{img("kosten-paar-kueche", "Älteres Ehepaar bespricht Unterlagen am Küchentisch", 1800, 1200, eager=True)}</div>
  </div>
</section>

<section class="section" id="preis">
  <div class="wrap price-grid">
    <div class="price-card rise">
      <span class="from">24-Stunden-Betreuung</span>
      <!-- Preis ist eine Schätzung, mit Herzweg24 abstimmen -->
      <span class="amount">ab ca. {eur(PREIS_AB)}</span>
      <span class="per">pro Monat, vor Abzug der Zuschüsse</span>
      <p class="note">Den genauen Preis nennen wir Ihnen nach dem kostenlosen Beratungsgespräch in einem schriftlichen Angebot.</p>
      <div class="hero-actions">{btn_call()}</div>
    </div>
    <div class="rise">
      <h2>Wovon der Preis abhängt</h2>
      <p class="lead">Jede Familie braucht etwas anderes. Diese Punkte machen den Unterschied:</p>
      <ul class="factor-list">{factor_html}</ul>
    </div>
  </div>
</section>

<section class="section everyday" id="zuschuesse">
  <div class="wrap">
    <div class="aid-head rise"><h2>Diese Zuschüsse gibt es</h2><p class="lead">Viele Familien zahlen deutlich weniger, als sie anfangs denken. Diese Leistungen der Pflegekasse und des Finanzamts können Sie nutzen.</p></div>
    <ul class="aid-list" data-group>
      <li class="r">
        <p class="fig">{eur(347)} bis {eur(990)}<small>pro Monat</small></p>
        <div><h3>Pflegegeld</h3><p>Ab Pflegegrad 2 zahlt die Pflegekasse jeden Monat Pflegegeld an Ihren Angehörigen. Das Geld ist frei verwendbar und viele Familien setzen es für die Betreuung ein.</p><ul class="pg-inline">{pg_html}</ul></div>
      </li>
      <li class="r">
        <p class="fig">bis {eur(3539)}<small>pro Jahr</small></p>
        <div><h3>Verhinderungspflege</h3><p>Wenn Sie als pflegende Angehörige verhindert sind, etwa durch Urlaub oder Krankheit, übernimmt die Pflegekasse ab Pflegegrad 2 Kosten für eine Ersatzpflege, für bis zu acht Wochen im Jahr. Der Betrag ist ein gemeinsames Budget mit der Kurzzeitpflege.</p><p>Das Pflegegeld wird in dieser Zeit zur Hälfte weitergezahlt.</p></div>
      </li>
      <li class="r">
        <p class="fig">bis {eur(4000)}<small>Steuerermäßigung pro Jahr</small></p>
        <div><h3>Steuervorteil</h3><p>Kosten für Betreuung im Haushalt können Sie bei der Steuer geltend machen: 20 Prozent der Kosten, höchstens 4.000 Euro im Jahr. Wichtig sind eine Rechnung und die Zahlung per Überweisung.</p></div>
      </li>
      <li class="r">
        <p class="fig">bis {eur(131)}<small>pro Monat, ab Pflegegrad 1</small></p>
        <div><h3>Entlastungsbetrag</h3><p>Den Entlastungsbetrag gibt es für Angebote zur Unterstützung im Alltag. Bei uns können Sie ihn für die Alltagsbegleitung einsetzen. Nicht genutzte Beträge können Sie noch bis zum 30. Juni des Folgejahres verwenden.</p></div>
      </li>
    </ul>
    <p class="task-note rise"><i class="ph ph-info" aria-hidden="true"></i><span>Stand 2026, Quelle Bundesgesundheitsministerium. Welche Leistungen Ihnen konkret zustehen, klärt Ihre Pflegekasse.</span></p>
  </div>
</section>

<section class="calc-band" id="rechenbeispiel">
  <div class="calc-grid rise">
    <div class="calc-copy">
      <h2>Ein Rechenbeispiel</h2>
      <p>So kann es für eine Familie aussehen, deren Mutter Pflegegrad 3 hat. Ein Beispiel, kein Angebot: Ihr tatsächlicher Preis hängt von Ihrer Situation ab.</p>
      <p>Die Steuerermäßigung kommt nicht monatlich, sondern mit der Steuererklärung. Hier ist sie auf den Monat umgerechnet.</p>
    </div>
    <div class="ledger">
      <p class="ledger-title">Beispiel bei Pflegegrad 3</p>
      <dl>
        <div><dt>24-Stunden-Betreuung</dt><dd>{eur(PREIS_AB)}</dd></div>
        <div><dt>Pflegegeld</dt><dd class="minus">− {eur(beispiel_pg)}</dd></div>
        <div><dt>Steuerermäßigung, umgerechnet</dt><dd class="minus">− ca. {eur(steuer_monat)}</dd></div>
        <div class="total"><dt>Bleibt pro Monat</dt><dd>ca. {eur(effektiv)}</dd></div>
      </dl>
      <p class="small">Ohne Verhinderungspflege und Entlastungsbetrag gerechnet.</p>
    </div>
  </div>
</section>

<section class="section incl">
  <div class="wrap">
    <h2 class="rise">Was im Preis steckt und was Sie beitragen</h2>
    <div class="two-col">
      <div class="info-card rise">
        <h3><i class="ph ph-handshake" aria-hidden="true"></i>Das bekommen Sie von uns</h3>
        {checks(["Persönliche Beratung bei Ihnen zuhause", "Eine Betreuungskraft, die zu Ihrer Familie passt", "Legale Beschäftigung über Partneragenturen mit A1-Bescheinigung", "Persönliche Begleitung bei jedem Wechsel", "Zeitnaher Austausch, wenn es menschlich nicht passt", "Feste Ansprechpartner, auch außerhalb der Telefonzeiten"])}
      </div>
      <div class="info-card rise">
        <h3><i class="ph ph-house" aria-hidden="true"></i>Das stellen Sie bereit</h3>
        {checks(["Ein eigenes, möbliertes Zimmer", "Einen Internetzugang", "Die Mitbenutzung von Bad und Küche"])}
        <div class="alltag-cost"><i class="ph ph-hand-heart" aria-hidden="true"></i><p><strong>Nur stundenweise Hilfe nötig?</strong> Die Alltagsbegleitung kann über den Entlastungsbetrag laufen. <a href="leistungen.html#alltagsbegleitung">Zur Alltagsbegleitung</a></p></div>
      </div>
    </div>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Fragen zu Kosten und Abrechnung</h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{kfaq_html}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return finalize(main, K_CSS, "kosten", "Kosten 24-Stunden-Pflege: Preise, Pflegegeld und Zuschüsse | Herzweg24",
                    "Was kostet 24-Stunden-Pflege? Preise, Pflegegeld 2026, Verhinderungspflege, Entlastungsbetrag und Steuervorteil verständlich erklärt. Mit Rechenbeispiel.")


# ---------------------------------------------------------------- Über uns
# Platzhalter: Kurzporträts und Geschichte mit Herzweg24 abstimmen.
BIOS = [("Alexandra Fanderl", "Über 8 Jahre in der Pflege", "team-alexandra", "Alexandra kennt den Pflegealltag aus vielen Jahren Erfahrung. Sie weiß, worauf es zuhause wirklich ankommt, und schaut genau hin, welche Betreuungskraft zu Ihrer Familie passt."),
        ("Elena Fanderl", "Sozialpädagogin", "team-elena", "Elena nimmt sich Zeit für Ihre Fragen und hat dabei die ganze Familie im Blick, nicht nur die Pflege. Gerade am Anfang, wenn vieles neu ist, ist sie für Sie da."),
        ("Ralf Fanderl", "Organisation und Verwaltung", "team-ralf", "Ralf kümmert sich um Organisation und Verwaltung. Er sorgt dafür, dass im Hintergrund alles rund läuft, damit Alexandra und Elena sich ganz auf Sie und Ihre Familie konzentrieren können.")]

U_CSS = L_CSS + """
.about-hero { background: var(--cream); padding-block: clamp(3.5rem, 2.5rem + 4vw, 6rem); }
.about-hero h1 { max-width: 16ch; font-size: clamp(2.3rem, 1.5rem + 2.8vw, 3.6rem); }
.about-hero .lead { margin-top: 1.25rem; max-width: 50ch; }
.about-hero .hero-actions { margin-top: 2rem; }
.people { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1.5rem, 3vw, 3rem); align-items: start; }
.people li:nth-child(2) { margin-top: clamp(2rem, 5vw, 5rem); }
.people .photo { aspect-ratio: 4 / 5; }
.people .photo img { object-position: 50% 25%; }
.people h3 { font-size: 1.35rem; margin-top: 1.25rem; }
.people .role { color: var(--red-dark); font-weight: 600; margin: .2rem 0 .75rem; }
.people p:not(.role) { color: var(--ink-soft); }
.people-head { max-width: 40rem; margin-bottom: clamp(2.5rem, 4vw, 3.5rem); }
.people-head .lead { margin-top: 1rem; }
.story { max-width: 46rem; margin-inline: auto; }
.story .big { font-family: var(--display); font-weight: 700; font-size: clamp(1.7rem, 1.2rem + 1.8vw, 2.5rem); line-height: 1.2; letter-spacing: -.02em; color: var(--ink); }
.story .big .accent { color: var(--red); }
.story p:not(.big) { margin-top: 1.25rem; color: var(--ink-soft); font-size: 1.1rem; }
.values { list-style: none; margin: clamp(2.5rem, 4vw, 3.5rem) 0 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(2rem, 4vw, 3.5rem) clamp(2rem, 6vw, 6rem); }
.values li { border-top: 1px solid var(--line); padding-top: 1.5rem; display: grid; grid-template-columns: 2.75rem 1fr; gap: .3rem 1rem; }
.values .ph { grid-row: span 2; font-size: 1.9rem; color: var(--red); }
.values h3 { font-size: 1.25rem; }
.values p { color: var(--ink-soft); }
.region-band { padding-inline: clamp(0rem, 2vw, 1.25rem); padding-bottom: clamp(4.5rem, 3rem + 5vw, 8rem); }
.region-grid { max-width: 1400px; margin-inline: auto; background: var(--red); color: #fff; border-radius: var(--radius); display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: clamp(2rem, 5vw, 5rem); padding: clamp(2.5rem, 6vw, 5.5rem) clamp(1.5rem, 6vw, 6rem); }
.region-grid h2 { color: #fff; }
.region-copy > p { color: rgb(255 255 255 / .92); margin-top: 1rem; max-width: 48ch; }
.region-copy .chip-list li { background: rgb(255 255 255 / .14); color: #fff; }
.region-copy h3 { color: #fff; font-size: 1.1rem; margin-top: 2rem; }
.office { background: #fff; color: var(--ink); border-radius: var(--radius); padding: clamp(1.5rem, 3vw, 2.25rem); align-self: start; }
.office h3 { display: flex; align-items: center; gap: .55rem; font-size: 1.25rem; margin-bottom: 1rem; }
.office h3 .ph { color: var(--red); font-size: 1.5rem; }
.office address { font-style: normal; line-height: 1.6; }
.office dl { margin: 1.25rem 0 0; }
.office dl div { display: flex; justify-content: space-between; gap: 1rem; padding: .7rem 0; border-top: 1px solid var(--line); }
.office dt { color: var(--ink-soft); }
.office dd { margin: 0; font-weight: 600; text-align: right; }
.office .hero-actions { margin-top: 1.5rem; }
@media (max-width: 960px) {
  .people, .values, .region-grid { grid-template-columns: 1fr; }
  .people li:nth-child(2) { margin-top: 0; }
  .people .photo { aspect-ratio: 4 / 4.2; }
  .region-band { padding-inline: 0; }
  .region-grid { border-radius: 0; }
}
"""

def ueber_uns():
    people = "".join(f'<li class="r"><div class="photo">{img(f, n, 960, 1200, eager=None)}</div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></li>' for n, r, f, b in BIOS)
    values = [("ph-hand-heart", "Persönlich statt Hotline", "Sie haben feste Ansprechpartner, die Ihre Familie kennen. Auch außerhalb der Telefonzeiten."),
              ("ph-house", "Vor Ort bei Ihnen", "Im Umkreis von etwa 50 km um Amberg kommen wir zum Beratungsgespräch zu Ihnen nach Hause."),
              ("ph-chat-circle-text", "Ehrlich beraten", "Wir sagen Ihnen offen, welche Unterstützung sinnvoll ist, und Sie bekommen ein klares, schriftliches Angebot."),
              ("ph-arrows-clockwise", "Verlässlich begleitet", "Wir begleiten jeden Wechsel der Betreuungskraft persönlich. Passt es menschlich nicht, tauschen wir zeitnah aus.")]
    values_html = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{d}</p></li>' for ic, t, d in values)
    places = [p.strip() for p in PLACES.replace(" und ", ", ").split(",")]
    main = f"""
<section class="hero page-split">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Ein Familienbetrieb <span class="accent">aus Ammerthal</span></h1>
      <p class="lead rise">Hinter Herzweg24 stehen Alexandra, Elena und Ralf Fanderl. Wir vermitteln Betreuung so, wie wir sie uns für unsere eigene Familie wünschen würden.</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
    <div class="hero-media rise">{img("team-gruppe", "Alexandra, Ralf und Elena Fanderl vor dem Herzweg24-Logo", 1800, 1301, eager=True)}</div>
  </div>
</section>

<section class="section" id="team">
  <div class="wrap">
    <div class="people-head rise"><h2>Die Menschen hinter Herzweg24</h2><p class="lead">Wenn Sie bei uns anrufen, sprechen Sie mit einem von uns dreien. Kein Callcenter, keine Warteschleife.</p></div>
    <!-- Kurzporträts sind Platzhalter, mit Herzweg24 abstimmen -->
    <ul class="people" data-group>{people}</ul>
  </div>
</section>

<section class="section everyday" id="geschichte">
  <div class="wrap">
    <div class="story rise">
      <!-- Geschichte ist ein Platzhalter, mit Herzweg24 abstimmen -->
      <p class="big">Wir wissen, wie es sich anfühlt, wenn Pflege <span class="accent">plötzlich Thema</span> wird.</p>
      <p>Als in unserer eigenen Familie Pflege nötig wurde, standen wir vor denselben Fragen wie viele Familien heute: Wer hilft uns? Was ist erlaubt? Was kostet das, und wem können wir vertrauen?</p>
      <p>Gute Antworten waren schwer zu finden. Genau deshalb haben wir Herzweg24 gegründet. Wir möchten, dass Familien in der Oberpfalz eine Anlaufstelle haben, bei der sie ehrlich beraten und persönlich begleitet werden.</p>
    </div>
  </div>
</section>

<section class="section" id="werte">
  <div class="wrap">
    <h2 class="rise">Darauf können Sie sich verlassen</h2>
    <ul class="values" data-group>{values_html}</ul>
    <a class="more-link rise" href="betreuungskraefte.html">Wer unsere Betreuungskräfte sind<i class="ph ph-arrow-right" aria-hidden="true"></i></a>
  </div>
</section>

<section class="region-band" id="einsatzgebiet">
  <div class="region-grid rise">
    <div class="region-copy">
      <h2>Zuhause in der Oberpfalz</h2>
      <p>Wir kommen aus Ammerthal und kennen die Region. Für die Beratung vor Ort fahren wir im Umkreis von etwa 50 km um Amberg zu Ihnen, darüber hinaus vermitteln wir ebenfalls und beraten Sie am Telefon.</p>
      <h3>Beratung vor Ort, zum Beispiel in</h3>
      <ul class="chip-list">{"".join(f"<li>{p}</li>" for p in places)}</ul>
      <h3>Alltagsbegleitung bieten wir an in</h3>
      <ul class="chip-list">{"".join(f"<li>{r}</li>" for r in ALLTAG_REGIONEN)}</ul>
    </div>
    <div class="office">
      <h3><i class="ph ph-clock" aria-hidden="true"></i>Erreichbarkeit</h3>
      <dl>
        <div><dt>Mo bis Do</dt><dd>9 bis 18 Uhr</dd></div>
        <div><dt>Fr und Sa</dt><dd>9 bis 12 Uhr</dd></div>
      </dl>
      <div class="hero-actions">{btn_call()}</div>
    </div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return finalize(main, U_CSS, "ueber", "Über uns: Familienbetrieb aus Ammerthal | Herzweg24",
                    "Herzweg24 ist ein Familienbetrieb aus Ammerthal. Lernen Sie Alexandra, Elena und Ralf Fanderl kennen, Ihre festen Ansprechpartner für 24-Stunden-Betreuung in der Oberpfalz.")

# ---------------------------------------------------------------- Betreuungskräfte
BK_CSS = U_CSS + """
.who-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.who-grid .lead + p, .who-grid p + p { margin-top: 1rem; }
.who-grid p:not(.lead) { color: var(--ink-soft); }
.legal-head { margin-top: clamp(3rem, 5vw, 4.5rem); max-width: 44rem; }
.legal-head .sub-head { margin-top: 0; }
.legal-head p { color: var(--ink-soft); margin-top: .6rem; }
.legal-flow { list-style: none; margin: 1.75rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1.5rem, 3vw, 2.5rem); }
.legal-flow li { position: relative; background: var(--cream); border-radius: var(--radius); padding: clamp(1.4rem, 2.5vw, 2rem); }
.legal-flow li > .ph { font-size: 1.8rem; color: var(--red); }
.legal-flow h3 { font-size: 1.2rem; margin: .8rem 0 .4rem; }
.legal-flow p { color: var(--ink-soft); font-size: 1rem; }
.legal-flow .flow-arrow { position: absolute; top: 50%; left: calc(-1 * clamp(1.5rem, 3vw, 2.5rem)); width: clamp(1.5rem, 3vw, 2.5rem); text-align: center; transform: translateY(-50%); color: var(--red); font-size: 1.2rem; }
.care-list { list-style: none; margin: 0; padding: 0; }
.care-list li { display: grid; grid-template-columns: 2.25rem 1fr; gap: .2rem .9rem; padding: 1.1rem 0; border-top: 1px solid var(--line); }
.care-list li:first-child { border-top: 0; padding-top: 0; }
.care-list .ph { grid-row: span 2; font-size: 1.6rem; color: var(--red); }
.care-list strong { font-family: var(--display); font-size: 1.1rem; }
.care-list span { color: var(--ink-soft); font-size: 1rem; }
.care-copy .night { margin-top: 1.75rem; padding: 1rem 1.2rem; background: rgb(0 0 0 / .12); border-radius: 12px; font-size: 1rem; }
.care-copy .night strong { color: #fff; }
.region-band.care-band { padding-top: clamp(4.5rem, 3rem + 5vw, 8rem); }
.wish-head { max-width: 44rem; }
.wish-head .lead { margin-top: 1rem; }
.change-grid { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.change-grid .lead { margin-top: 1rem; }
.change-grid .hero-actions { margin-top: 2rem; }
@media (min-width: 961px) { .change-copy { position: sticky; top: 7rem; } }
.change-list { list-style: none; margin: 0; padding: 0; }
.change-list li { display: grid; grid-template-columns: 2.75rem 1fr; gap: .3rem 1rem; padding: 1.6rem 0; border-top: 1px solid var(--line); }
.change-list li:last-child { border-bottom: 1px solid var(--line); }
.change-list .ph { grid-row: span 2; font-size: 1.9rem; color: var(--red); }
.change-list h3 { font-size: 1.25rem; }
.change-list p { color: var(--ink-soft); }
@media (max-width: 960px) {
  .who-grid, .legal-flow, .change-grid { grid-template-columns: 1fr; }
  .legal-flow .flow-arrow { top: auto; bottom: 100%; left: 50%; width: auto; height: clamp(1.5rem, 3vw, 2.5rem); line-height: clamp(1.5rem, 3vw, 2.5rem); transform: translateX(-50%) rotate(90deg); }
}
"""

def betreuungskraefte():
    flow = [("ph-handshake", "Feste Partneragentur", "Die Betreuungskraft ist bei einer unserer festen Partneragenturen in ihrem Heimatland beschäftigt."),
            ("ph-shield-check", "A1-Bescheinigung", "Die A1-Bescheinigung bestätigt, dass sie in ihrem Heimatland sozialversichert ist, auch während sie bei Ihnen in Deutschland arbeitet."),
            ("ph-house", "Einsatz bei Ihnen", "Die Betreuungskraft zieht bei Ihrem Angehörigen ein. Wir vermitteln, stimmen alles ab und bleiben Ihr Ansprechpartner vor Ort.")]
    flow_html = "".join(f'<li class="r">{"<i class=\"ph ph-arrow-right flow-arrow\" aria-hidden=\"true\"></i>" if i else ""}<i class="ph {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(flow))
    care = [("ph-clock", "Geregelte Pausen und Freizeit", "Jeden Tag, fest abgesprochen mit Ihrer Familie."),
            ("ph-bed", "Ein eigenes Zimmer", "Möbliert, als Rückzugsort nur für sie."),
            ("ph-chat-circle-text", "Internetzugang", "Damit sie Kontakt zu ihrer Familie zuhause halten kann."),
            ("ph-cooking-pot", "Bad und Küche mitbenutzen", "Sie lebt mit im Haushalt, ganz selbstverständlich.")]
    care_html = "".join(f'<li><i class="ph {ic}" aria-hidden="true"></i><strong>{t}</strong><span>{d}</span></li>' for ic, t, d in care)
    wishes = [("ph-translate", "Deutschkenntnisse", "Von einfacher Verständigung bis gutem Deutsch. Sagen Sie uns, wie wichtig Ihnen das Gespräch ist."),
              ("ph-car-profile", "Führerschein", "Praktisch für Arzttermine, Einkäufe und Ausflüge, gerade auf dem Land."),
              ("ph-heart", "Nichtraucher", "Wenn im Haus nicht geraucht werden soll, berücksichtigen wir das bei der Auswahl."),
              ("ph-users-three", "Betreuung für zwei", "Zum Beispiel für ein Ehepaar, das gemeinsam zuhause bleiben möchte.")]
    wish_html = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{d}</p></li>' for ic, t, d in wishes)
    change = [("ph-calendar-check", "Anreise in 5 bis 10 Tagen", "So schnell kann eine Betreuungskraft nach dem Beratungsgespräch bei Ihnen sein. Gibt es einen festen Termin, etwa die Entlassung aus dem Krankenhaus, planen wir darauf hin."),
              ("ph-arrows-clockwise", "Wechsel alle 2 bis 3 Monate", "Danach fährt die Betreuungskraft nach Hause und eine Kollegin oder ein Kollege übernimmt. Wir planen jeden Wechsel so, dass Ihr Angehöriger nicht ohne Betreuung ist."),
              ("ph-hand-heart", "Wenn es menschlich nicht passt", "Das kommt vor und ist niemandes Schuld. Sagen Sie es uns, dann tauschen wir die Betreuungskraft zeitnah aus."),
              ("ph-phone", "Wir bleiben erreichbar", "Bei Fragen oder Sorgen rufen Sie uns direkt an, auch außerhalb der Telefonzeiten. Sie sprechen immer mit Alexandra, Elena oder Ralf.")]
    change_html = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><h3>{t}</h3><p>{d}</p></li>' for ic, t, d in change)
    bfaq = [("Bei wem ist die Betreuungskraft angestellt?", "Bei einer unserer festen Partneragenturen in ihrem Heimatland. Von dort wird sie mit A1-Bescheinigung zu Ihnen entsandt. Herzweg24 vermittelt, stimmt alles mit Ihnen ab und begleitet die ganze Betreuung."),
            ("Was ist eine A1-Bescheinigung?", "Ein Nachweis der Sozialversicherung im Heimatland. Er bestätigt, dass die Betreuungskraft dort renten-, kranken- und unfallversichert bleibt, während sie vorübergehend in Deutschland arbeitet."),
            ("Bleibt immer dieselbe Betreuungskraft?", "Nach 2 bis 3 Monaten wechselt sie in der Regel mit einer Kollegin oder einem Kollegen. Jeden Wechsel planen und begleiten wir persönlich."),
            ("Kann eine Betreuungskraft auch zwei Personen betreuen?", "Ja, zum Beispiel ein Ehepaar im selben Haushalt. Das besprechen wir im Beratungsgespräch, denn es wirkt sich auf den Preis aus."),
            ("Was übernimmt die Betreuungskraft nicht?", "Medizinische Behandlungspflege wie Spritzen, Verbandswechsel oder das Stellen von Medikamenten nach ärztlicher Anordnung. Das übernimmt ein ambulanter Pflegedienst, mit dem sich die Betreuungskraft gut ergänzt.")]
    bfaq_html = '<div class="faq-list">' + "".join(f'<details><summary>{q}<i class="ph ph-caret-down" aria-hidden="true"></i></summary><p class="answer">{a}</p></details>' for q, a in bfaq) + "</div>"
    main = f"""
<section class="hero page-split">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Die Menschen, die <span class="accent">bei Ihren Angehörigen einziehen</span></h1>
      <p class="lead rise">Eine Betreuungskraft lebt mit im Haus, teilt den Alltag und ist da, wenn sie gebraucht wird. Hier lesen Sie, wer zu Ihnen kommt, wie das geregelt ist und wie wir die passende Person finden.</p>
      <div class="hero-actions rise">{btn_call()}{btn_form()}</div>
    </div>
    <div class="hero-media rise">{img("betreuung-alltag-sofa", "Ältere Dame liest auf dem Sofa, im Hintergrund räumt die Betreuerin den Tisch ab", 1800, 1350, eager=True)}</div>
  </div>
</section>

<section class="section" id="wer">
  <div class="wrap">
    <div class="who-grid">
      <h2 class="rise">Wer zu Ihnen kommt</h2>
      <div class="rise">
        <p class="lead">Unsere Betreuungskräfte kommen überwiegend aus Polen und Osteuropa. Sie wohnen für die Zeit ihres Einsatzes bei Ihrem Angehörigen und kümmern sich um Haushalt, Grundpflege und Gesellschaft.</p>
        <p>Bevor jemand anreist, lernen wir Ihre Familie beim Beratungsgespräch kennen. Danach suchen wir eine Betreuungskraft, die zu Ihrem Angehörigen, seinem Alltag und Ihren Wünschen passt.</p>
      </div>
    </div>
    <div class="legal-head rise"><h3 class="sub-head">Legal und abgesichert</h3><p>Die Betreuung läuft über das sogenannte Entsendemodell. Das ist in der EU klar geregelt.</p></div>
    <ol class="legal-flow" data-group>{flow_html}</ol>
  </div>
</section>

<section class="region-band care-band" id="arbeitszeit">
  <div class="region-grid rise">
    <div class="care-copy region-copy">
      <h2>Rund um die Uhr da heißt nicht rund um die Uhr arbeiten</h2>
      <p>Die Betreuungskraft ist im Haus und damit da, wenn Ihr Angehöriger sie braucht. Damit sie das auf Dauer gut und gerne macht, braucht sie wie jeder Mensch Pausen, Ruhe und einen Ort für sich.</p>
      <p class="night"><strong>Wird auch nachts regelmäßig Hilfe gebraucht?</strong> Dann sprechen wir das im Beratungsgespräch offen an. Einsätze in der Nacht planen wir gezielt ein, sie wirken sich auch auf den Preis aus.</p>
    </div>
    <div class="office">
      <h3><i class="ph ph-house" aria-hidden="true"></i>Das gehört dazu</h3>
      <ul class="care-list">{care_html}</ul>
    </div>
  </div>
</section>

<section class="section everyday" id="wuensche">
  <div class="wrap">
    <div class="wish-head rise"><h2>Das können Sie sich wünschen</h2><p class="lead">Jede Familie ist anders. Sagen Sie uns, was Ihnen wichtig ist, wir berücksichtigen es bei der Auswahl.</p></div>
    <ul class="task-grid" data-group>{wish_html}</ul>
    <p class="task-note rise"><i class="ph ph-info" aria-hidden="true"></i><span><strong>Gut zu wissen:</strong> Deutschkenntnisse, Führerschein, Einsätze in der Nacht und die Betreuung von zwei Personen beeinflussen den Preis. <a href="kosten.html">Mehr zu Kosten und Zuschüssen</a></span></p>
  </div>
</section>

<section class="section" id="wechsel">
  <div class="wrap change-grid">
    <div class="change-copy rise">
      <h2>Anreise, Wechsel und Austausch</h2>
      <p class="lead">Eine Betreuung läuft oft über Monate oder Jahre. Damit das gut klappt, begleiten wir jeden Schritt persönlich.</p>
      <div class="hero-actions">{btn_call()}</div>
    </div>
    <ul class="change-list" data-group>{change_html}</ul>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Fragen zu unseren Betreuungskräften</h2><p class="lead">Ihre Frage ist nicht dabei? Rufen Sie uns einfach an.</p></div>
    <div class="rise">{bfaq_html}</div>
  </div>
</section>

<section class="section contact" id="kontakt"><div class="wrap">{contact_block(dark=True)}</div></section>
"""
    return finalize(main, BK_CSS, "bk", "Betreuungskräfte: wer zu Ihnen kommt | Herzweg24",
                    "Wer sind die Betreuungskräfte von Herzweg24? Herkunft, rechtliche Absicherung mit A1-Bescheinigung, Freizeit, Wünsche und Wechsel. Persönlich begleitet aus Ammerthal.")

# ---------------------------------------------------------------- Kontakt
FORM_CSS = r"""
.form-sec { scroll-margin-top: 6rem; }
.form-grid { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.form-grid .lead { margin-top: 1rem; }
@media (min-width: 961px) { .form-intro { position: sticky; top: 7rem; } }
.form-promise { list-style: none; margin: 1.75rem 0 0; padding: 0; display: grid; gap: .8rem; }
.form-promise li { display: flex; gap: .7rem; align-items: flex-start; color: var(--ink-soft); }
.form-promise .ph { color: var(--red); font-size: 1.25rem; margin-top: .15rem; }
.lead-form { background: #fff; border-radius: var(--radius); padding: clamp(1.4rem, 3vw, 2.5rem); box-shadow: 0 0 0 1px var(--line), 0 30px 60px -40px rgb(122 53 54 / .45); }
.lead-form .req-note { font-size: .95rem; color: var(--ink-soft); margin-bottom: 1.5rem; }
.f-row { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: auto auto auto; column-gap: 1.25rem; }
@supports (grid-template-rows: subgrid) { .f-row > .f-field { grid-row: span 3; grid-template-rows: subgrid; row-gap: .45rem; } .f-row .f-field > label { align-self: end; } }
.f-field { display: grid; gap: .45rem; margin-bottom: 1.35rem; align-content: start; }
.f-field > label, .f-field legend { font-weight: 600; color: var(--ink); font-size: 1rem; padding: 0; }
.f-field .opt { font-weight: 400; color: var(--ink-soft); }
.f-field input[type=text], .f-field input[type=tel], .f-field input[type=email], .f-field input[type=date], .f-field textarea {
  width: 100%; font: inherit; font-size: 1.05rem; color: var(--ink); background: #fff; border: 1.5px solid #b8a9a5; border-radius: 12px; padding: .8rem .95rem; min-height: 3.1rem;
  transition: border-color 160ms var(--ease-out), box-shadow 160ms var(--ease-out); }
.f-field textarea { min-height: 7.5rem; resize: vertical; line-height: 1.5; }
.f-field input::placeholder, .f-field textarea::placeholder { color: #776966; }
.f-field input:focus, .f-field textarea:focus { outline: none; border-color: var(--red); box-shadow: 0 0 0 3px rgb(174 84 82 / .2); }
.f-field input[aria-invalid="true"], .f-field textarea[aria-invalid="true"] { border-color: var(--red-dark); background: #fff8f7; }
.f-hint { font-size: .92rem; color: var(--ink-soft); }
.f-error { display: none; align-items: center; gap: .4rem; font-size: .95rem; font-weight: 600; color: var(--red-dark); }
.f-error .ph { font-size: 1.05rem; }
.f-field.has-error .f-error { display: flex; }
fieldset.f-field { border: 0; margin: 0 0 1.35rem; padding: 0; min-width: 0; }
.choices { display: grid; grid-template-columns: repeat(var(--n, 3), minmax(0, 1fr)); gap: .6rem; }
.choice { position: relative; display: flex; align-items: center; gap: .65rem; padding: .85rem 1rem; border: 1.5px solid #b8a9a5; border-radius: 12px; cursor: pointer; font-weight: 500; line-height: 1.3; transition: border-color 160ms var(--ease-out), background-color 160ms var(--ease-out); }
.choice input { appearance: none; flex: none; width: 1.2rem; height: 1.2rem; margin: 0; border: 1.5px solid #8f7f7b; border-radius: 999px; display: grid; place-items: center; transition: border-color 160ms var(--ease-out); }
.choice input::after { content: ""; width: .6rem; height: .6rem; border-radius: 999px; background: var(--red); transform: scale(0); transition: transform 180ms var(--ease-out); }
.choice input:checked { border-color: var(--red); }
.choice input:checked::after { transform: scale(1); }
.choice:has(input:checked) { border-color: var(--red); background: var(--cream); }
.choice:has(input:focus-visible) { box-shadow: 0 0 0 3px rgb(174 84 82 / .25); }
@media (hover: hover) and (pointer: fine) { .choice:hover { border-color: var(--red); } }
.f-field.has-error .choice { border-color: var(--red-dark); }
.consent { display: grid; grid-template-columns: 1.35rem 1fr; gap: .75rem; align-items: start; cursor: pointer; font-weight: 400 !important; color: var(--ink-soft) !important; line-height: 1.5; }
.consent input { appearance: none; width: 1.35rem; height: 1.35rem; margin: .1rem 0 0; border: 1.5px solid #8f7f7b; border-radius: 6px; display: grid; place-items: center; cursor: pointer; transition: background-color 160ms var(--ease-out), border-color 160ms var(--ease-out); }
.consent input::after { content: ""; width: .35rem; height: .65rem; border: solid #fff; border-width: 0 2px 2px 0; transform: rotate(45deg) translate(-1px, -1px) scale(0); transition: transform 160ms var(--ease-out); }
.consent input:checked { background: var(--red); border-color: var(--red); }
.consent input:checked::after { transform: rotate(45deg) translate(-1px, -1px) scale(1); }
.consent input:focus-visible { box-shadow: 0 0 0 3px rgb(174 84 82 / .25); }
.consent a { color: var(--red-dark); }
.hp { position: absolute !important; left: -9999px !important; width: 1px; height: 1px; overflow: hidden; }
.form-submit { display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; margin-top: .5rem; }
.form-submit .btn { min-width: 14rem; }
.form-submit .btn[disabled] { opacity: .7; cursor: progress; }
.form-submit small { color: var(--ink-soft); font-size: .92rem; }
.form-alert { display: none; gap: .6rem; align-items: flex-start; padding: .9rem 1rem; border-radius: 12px; background: #fff3f1; color: var(--red-dark); font-weight: 600; margin-bottom: 1.25rem; }
.form-alert.show { display: flex; }
.form-alert .ph { font-size: 1.2rem; margin-top: .1rem; }
.form-done { display: none; text-align: left; }
.form-done .ph-check { display: grid; place-items: center; width: 3.5rem; height: 3.5rem; border-radius: 999px; background: var(--cream); color: var(--red); font-size: 1.6rem; margin-bottom: 1.25rem; }
.form-done h3 { font-size: clamp(1.4rem, 1.2rem + .8vw, 1.8rem); }
.form-done p { color: var(--ink-soft); margin-top: .75rem; }
.form-done .hero-actions { margin-top: 1.5rem; }
.lead-form.sent form { display: none; }
.lead-form.sent .form-done { display: block; animation: doneIn 420ms var(--ease-out) both; }
@keyframes doneIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { .lead-form.sent .form-done { animation: none; } .choice input::after, .consent input::after { transition: none; } }
@media (max-width: 960px) { .form-grid { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .f-row { grid-template-columns: 1fr; grid-template-rows: none; gap: 0; } .f-row > .f-field { grid-row: auto; grid-template-rows: none; } .choices { grid-template-columns: 1fr; } .form-submit .btn { width: 100%; } }
"""

KT_CSS = U_CSS + FORM_CSS + """
.kontakt-hero .hero-grid { align-items: center; min-height: 0; padding-block: clamp(2.5rem, 2rem + 3vw, 5rem); }
.kontakt-hero .channels { margin-right: max(1.25rem, calc((100vw - 1200px) / 2)); }
@media (max-width: 960px) { .kontakt-hero .channels { margin: 0 1.25rem; } }
.kontakt-hero .hero-copy h1 { max-width: 17ch; }
.kontakt-hero h1 .accent { display: block; }
.people-row { display: flex; align-items: center; gap: 1rem; margin-top: 2rem; }
.avatars { display: flex; flex: none; }
.avatars img { width: 4.25rem; height: 4.25rem; border-radius: 999px; object-fit: cover; border: 3px solid var(--cream); box-shadow: 0 6px 16px -8px rgb(122 53 54 / .5); }
.avatars img { position: relative; }
.avatars img + img { margin-left: -.85rem; }
.avatars img:nth-child(1) { z-index: 3; }
.avatars img:nth-child(2) { z-index: 2; }
.people-row p { display: grid; gap: .1rem; line-height: 1.35; }
.people-row strong { font-family: var(--display); font-size: 1.1rem; }
.people-row span { color: var(--ink-soft); font-size: .98rem; }
.channels { background: #fff; border-radius: var(--radius); padding: .5rem; box-shadow: 0 0 0 1px var(--line), 0 30px 60px -36px rgb(122 53 54 / .45); }
.status { display: flex; align-items: flex-start; gap: .65rem; margin: .4rem .4rem .5rem; padding: .85rem 1rem; border-radius: 12px; background: var(--cream); font-size: .98rem; line-height: 1.45; }
.status .ph { flex: none; margin-top: .1rem; font-size: 1.15rem; color: var(--red); }
.status strong { color: var(--ink); }
.status[data-open="true"] .ph { color: var(--red-dark); }
.channel { display: grid; grid-template-columns: 3rem 1fr auto; gap: .1rem 1rem; align-items: center; padding: 1rem 1rem; border-radius: 12px; color: var(--ink); text-decoration: none; transition: background-color 180ms var(--ease-out); }
.channel + .channel { border-top: 1px solid var(--line); }
.channel small { grid-column: 2; grid-row: 1; }
.channel strong { grid-column: 2; grid-row: 2; }
.channel .go { grid-column: 3; grid-row: 1 / 3; }
.channel > .ph:first-child { grid-column: 1; grid-row: 1 / 3; display: grid; place-items: center; width: 3rem; height: 3rem; border-radius: 999px; background: var(--cream); color: var(--red); font-size: 1.35rem; }
.channel small { font-size: .92rem; color: var(--ink-soft); }
.channel strong { font-family: var(--display); font-size: clamp(1.15rem, 1rem + .5vw, 1.4rem); font-weight: 600; letter-spacing: -.01em; font-variant-numeric: tabular-nums; }
.channel.main strong { font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2.1rem); }
.channel .go { color: var(--red); font-size: 1.2rem; transition: transform 200ms var(--ease-out); }
@media (hover: hover) and (pointer: fine) { .channel:hover { background: var(--cream); } .channel:hover .go { transform: translateX(3px); } }
.channel:active { transform: scale(.99); }
.channel:focus-visible { outline: 2px solid var(--red); outline-offset: 2px; }
.prep-grid { display: grid; grid-template-columns: minmax(0, .85fr) minmax(0, 1.15fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
.prep-grid .lead { margin-top: 1rem; }
.prep-list { list-style: none; margin: 0; padding: 0; counter-reset: prep; }
.prep-list li { display: grid; grid-template-columns: 2.25rem 1fr; gap: .2rem .9rem; padding: 1.25rem 0; border-top: 1px solid var(--line); }
.prep-list li:last-child { border-bottom: 1px solid var(--line); }
.prep-list .ph { grid-row: span 2; font-size: 1.5rem; color: var(--red); margin-top: .1rem; }
.prep-list strong { font-family: var(--display); font-size: 1.15rem; }
.prep-list span { color: var(--ink-soft); }
.prep-note { margin-top: 1.5rem; color: var(--ink-soft); }
.region-band.visit-band { padding-top: clamp(4.5rem, 3rem + 5vw, 8rem); }
.visit-copy .chip-list { margin-top: 1.25rem; }
.office .btn-row { display: grid; gap: .6rem; margin-top: 1.5rem; }
@media (max-width: 960px) { .prep-grid { grid-template-columns: 1fr; } }
@media (max-width: 520px) { .channel { grid-template-columns: 2.5rem 1fr auto; gap: .1rem .8rem; padding: .9rem .7rem; } .channel > .ph:first-child { width: 2.5rem; height: 2.5rem; font-size: 1.15rem; } }
"""

FORM_JS = r"""<script>
(function () {
  window.dataLayer = window.dataLayer || [];
  var wrap = document.getElementById('anfrage-form'); if (!wrap) return;
  var form = wrap.querySelector('form'), started = false;
  var msgs = {
    name: 'Bitte geben Sie Ihren Vor- und Familiennamen ein.',
    telefon: 'Bitte geben Sie eine Telefonnummer ein, unter der wir Sie erreichen.',
    email: 'Bitte geben Sie eine gültige E-Mail-Adresse ein, z. B. name@beispiel.de.',
    einsatzort: 'Bitte geben Sie PLZ und Ort an, wo die Betreuung gebraucht wird.',
    beginn: 'Bitte wählen Sie ein Datum, ab wann die Betreuung beginnen soll.',
    kontaktweg: 'Bitte wählen Sie, wie wir Sie kontaktieren dürfen.',
    fragebogen: 'Bitte wählen Sie eine Option.',
    datenschutz: 'Bitte stimmen Sie der Verarbeitung Ihrer Angaben zu, damit wir Ihre Anfrage bearbeiten können.'
  };
  var d = new Date(), pad = function (n) { return (n < 10 ? '0' : '') + n; };
  form.beginn.min = d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  // Herkunft der Anfrage für Google Ads und CRM (gclid/UTM werden beim ersten Seitenaufruf gemerkt)
  try { var a = JSON.parse(sessionStorage.getItem('hw_attr') || '{}'); Object.keys(a).forEach(function (k) { if (form[k]) form[k].value = a[k]; }); } catch (e) {}
  form.seite.value = document.referrer || location.href;
  function check(name) {
    var el = form[name], field = form.querySelector('[data-field="' + name + '"]'), ok = true, v;
    if (name === 'kontaktweg' || name === 'fragebogen') ok = !!form.querySelector('input[name="' + name + '"]:checked');
    else if (name === 'datenschutz') ok = el.checked;
    else {
      v = el.value.trim();
      if (name === 'email') ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
      else if (name === 'telefon') ok = v.replace(/\D/g, '').length >= 6;
      else if (name === 'einsatzort') ok = /\d{5}/.test(v) && /[A-Za-zÄÖÜäöüß]{2,}/.test(v);
      else ok = v.length > 1;
    }
    field.classList.toggle('has-error', !ok);
    field.querySelectorAll('input:not([type=radio]), textarea').forEach(function (i) { i.setAttribute('aria-invalid', !ok); });
    if (!ok) field.querySelector('.f-error span').textContent = msgs[name];
    return ok;
  }
  form.addEventListener('input', function (e) {
    if (!started) { started = true; window.dataLayer.push({ event: 'form_start', form_id: 'kontaktanfrage' }); }
    var f = e.target.closest('[data-field]'); if (f && f.classList.contains('has-error')) check(f.dataset.field);
  });
  form.addEventListener('focusout', function (e) {
    var f = e.target.closest('[data-field]'); if (f && e.target.value && f.dataset.field !== 'kontaktweg' && f.dataset.field !== 'fragebogen') check(f.dataset.field);
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (form.website.value) return;
    var bad = Object.keys(msgs).filter(function (n) { return !check(n); }), alert = form.querySelector('.form-alert');
    if (bad.length) {
      alert.classList.add('show');
      alert.querySelector('span').textContent = bad.length === 1 ? 'Ein Feld fehlt noch. Bitte prüfen Sie die markierte Angabe.' : bad.length + ' Angaben fehlen noch. Bitte prüfen Sie die markierten Felder.';
      var first = form.querySelector('[data-field="' + bad[0] + '"] input, [data-field="' + bad[0] + '"] textarea'); first.focus();
      window.dataLayer.push({ event: 'form_error', form_id: 'kontaktanfrage', fields: bad.join(',') });
      return;
    }
    alert.classList.remove('show');
    var btn = form.querySelector('button[type=submit]'); btn.disabled = true; btn.lastChild.textContent = 'Wird gesendet …';
    // Prototyp: hier wird in WordPress an das Formular-Plugin gesendet (gleiche Feldnamen wie im Microsoft-Formular)
    setTimeout(function () {
      wrap.classList.add('sent');
      wrap.querySelector('.form-done h3').focus();
      window.dataLayer.push({ event: 'generate_lead', form_id: 'kontaktanfrage', kontaktweg: form.querySelector('input[name=kontaktweg]:checked').value, fragebogen: form.querySelector('input[name=fragebogen]:checked').value });
    }, 700);
  });
})();
</script>
</body>"""

KT_JS = """<script>
(function () {
  var el = document.getElementById('status'); if (!el) return;
  var p = new Intl.DateTimeFormat('de-DE', { timeZone: 'Europe/Berlin', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
  var g = function (t) { var x = p.find(function (q) { return q.type === t; }); return x ? x.value : ''; };
  var d = g('weekday').replace('.', ''), m = parseInt(g('hour'), 10) * 60 + parseInt(g('minute'), 10);
  var end = { Mo: 18, Di: 18, Mi: 18, Do: 18, Fr: 12, Sa: 12 }[d];
  var open = end && m >= 540 && m < end * 60;
  el.dataset.open = open;
  el.querySelector('span').innerHTML = open
    ? '<strong>Wir sind gerade erreichbar.</strong> Rufen Sie einfach an, heute bis ' + end + ' Uhr.'
    : '<strong>Gerade außerhalb unserer Telefonzeiten.</strong> Schreiben Sie uns per WhatsApp oder fordern Sie einen Rückruf an, wir melden uns.';
})();
</script>
</body>"""

def kontakt():
    channels = f"""<div class="channels rise">
  <p class="status" id="status" role="status"><i class="ph ph-clock" aria-hidden="true"></i><span>Mo bis Do 9 bis 18 Uhr, Fr und Sa 9 bis 12 Uhr</span></p>
  <a class="channel main" href="{TEL}" data-conversion="anruf"><i class="ph ph-phone" aria-hidden="true"></i><small>Telefon</small><strong>09628 7409897</strong><i class="ph ph-arrow-right go" aria-hidden="true"></i></a>
  <a class="channel" href="{WA}" target="_blank" rel="noopener" data-conversion="whatsapp"><i class="ph ph-whatsapp-logo" aria-hidden="true"></i><small>WhatsApp oder Mobil</small><strong>0170 5248684</strong><i class="ph ph-arrow-right go" aria-hidden="true"></i></a>
  <a class="channel" href="mailto:info@herzweg24.de"><i class="ph ph-envelope-simple" aria-hidden="true"></i><small>E-Mail</small><strong>info@herzweg24.de</strong><i class="ph ph-arrow-right go" aria-hidden="true"></i></a>
  <a class="channel" href="{FORM}" data-conversion="formular"><i class="ph ph-chat-circle-text" aria-hidden="true"></i><small>Wir rufen Sie zurück</small><strong>Kontaktformular</strong><i class="ph ph-arrow-right go" aria-hidden="true"></i></a>
</div>"""
    prep = [("ph-users-three", "Wer Unterstützung braucht", "Und wie es ihm oder ihr gerade geht, im Alltag und gesundheitlich."),
            ("ph-info", "Ob ein Pflegegrad vorliegt", "Oder ob er beantragt ist. Davon hängen die Zuschüsse der Pflegekasse ab."),
            ("ph-calendar-check", "Ab wann Hilfe gebraucht wird", "Zum Beispiel ab der Entlassung aus dem Krankenhaus."),
            ("ph-bed", "Wie die Wohnsituation ist", "Für die 24-Stunden-Betreuung braucht die Betreuungskraft ein eigenes Zimmer."),
            ("ph-heart", "Was Ihnen wichtig ist", "Etwa Deutschkenntnisse, Führerschein oder Nichtraucher.")]
    prep_html = "".join(f'<li class="r"><i class="ph {ic}" aria-hidden="true"></i><strong>{t}</strong><span>{d}</span></li>' for ic, t, d in prep)
    kfaq = [("Kostet die Beratung etwas?", "Nein. Das erste Gespräch ist kostenlos und unverbindlich, am Telefon oder bei Ihnen zuhause."),
            ("Wie schnell kann eine Betreuungskraft da sein?", "In der Regel 5 bis 10 Tage nach dem Beratungsgespräch. Wenn es eilt, sagen Sie es uns gleich beim ersten Anruf."),
            ("Was, wenn ich außerhalb der Telefonzeiten anrufe?", "Schreiben Sie uns per WhatsApp oder nutzen Sie das Kontaktformular. Wir melden uns, sobald wir wieder erreichbar sind."),
            ("Wo findet die Beratung statt?", "Bei Ihnen zuhause, im Umkreis von etwa 50 km um Amberg. Weiter entfernt beraten wir Sie am Telefon und vermitteln ebenfalls.")]
    kfaq_html = '<div class="faq-list">' + "".join(f'<details><summary>{q}<i class="ph ph-caret-down" aria-hidden="true"></i></summary><p class="answer">{a}</p></details>' for q, a in kfaq) + "</div>"
    main = f"""
<section class="hero page-split kontakt-hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Rufen Sie uns an. <span class="accent">Wir nehmen uns Zeit.</span></h1>
      <p class="lead rise">Kostenlos und unverbindlich. Am Telefon sprechen Sie direkt mit uns, nicht mit einem Callcenter.</p>
      <div class="people-row rise">
        <div class="avatars">{"".join(f'<img src="assets/img/{f}-rund.jpg" width="320" height="320" alt="{n}">' for n, r, f in [PEOPLE[2], PEOPLE[0], PEOPLE[1]])}</div>
        <p><strong>Ralf, Alexandra und Elena Fanderl</strong><span>Ihr Familienbetrieb in Ammerthal</span></p>
      </div>
    </div>
    {channels}
  </div>
</section>


<section class="section form-sec" id="anfrage">
  <div class="wrap form-grid">
    <div class="form-intro rise">
      <h2>Kostenlose Kontaktanfrage</h2>
      <p class="lead">Teilen Sie uns kurz mit, wie wir Sie erreichen können und wo die Betreuung benötigt wird. Wir melden uns persönlich und unverbindlich bei Ihnen.</p>
      <ul class="form-promise">
        <li><i class="ph ph-check" aria-hidden="true"></i>Kostenlos und unverbindlich</li>
        <li><i class="ph ph-check" aria-hidden="true"></i>Sie sprechen direkt mit Ralf, Alexandra oder Elena</li>
        <li><i class="ph ph-check" aria-hidden="true"></i>Ihre Angaben nutzen wir nur für Ihre Anfrage</li>
      </ul>
    </div>
    <div class="lead-form rise" id="anfrage-form">
      <form action="#" method="post" novalidate>
        <p class="req-note">Alle Felder außer der Nachricht sind Pflichtfelder.</p>
        <p class="form-alert" role="alert"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
        <div class="f-field" data-field="name" data-crm-label="Vor- Familienname">
          <label for="f-name">Vor- und Familienname</label>
          <input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name">
          <p class="f-error" id="e-name"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
        </div>
        <div class="f-row">
          <div class="f-field" data-field="telefon" data-crm-label="Telefonnummer des Ansprechpartners">
            <label for="f-tel">Telefonnummer des Ansprechpartners</label>
            <input id="f-tel" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="e-tel">
            <p class="f-error" id="e-tel"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
          </div>
          <div class="f-field" data-field="email" data-crm-label="E-Mail-Adresse des Ansprechpartners">
            <label for="f-mail">E-Mail-Adresse des Ansprechpartners</label>
            <input id="f-mail" name="email" type="email" autocomplete="email" required aria-describedby="e-mail">
            <p class="f-error" id="e-mail"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
          </div>
        </div>
        <div class="f-row">
          <div class="f-field" data-field="einsatzort" data-crm-label="Einsatzort der Betreuung (PLZ und Ort)">
            <label for="f-ort">Einsatzort der Betreuung (PLZ und Ort)</label>
            <input id="f-ort" name="einsatzort" type="text" autocomplete="off" placeholder="z. B. 92260 Ammerthal" required aria-describedby="e-ort">
            <p class="f-error" id="e-ort"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
          </div>
          <div class="f-field" data-field="beginn" data-crm-label="Gewünschter Betreuungsbeginn">
            <label for="f-beginn">Gewünschter Betreuungsbeginn</label>
            <input id="f-beginn" name="beginn" type="date" required aria-describedby="e-beginn">
            <p class="f-error" id="e-beginn"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
          </div>
        </div>
        <fieldset class="f-field" data-field="kontaktweg" data-crm-label="Wie dürfen wir Sie bevorzugt kontaktieren?" aria-describedby="e-weg">
          <legend>Wie dürfen wir Sie bevorzugt kontaktieren?</legend>
          <div class="choices" style="--n:3">
            <label class="choice"><input type="radio" name="kontaktweg" value="Telefon">Telefon</label>
            <label class="choice"><input type="radio" name="kontaktweg" value="E-Mail">E-Mail</label>
            <label class="choice"><input type="radio" name="kontaktweg" value="Telefon oder E-Mail">Telefon oder E-Mail</label>
          </div>
          <p class="f-error" id="e-weg"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
        </fieldset>
        <fieldset class="f-field" data-field="fragebogen" data-crm-label="Möchten Sie unseren ausführlichen Fragebogen erhalten?" aria-describedby="e-frage">
          <legend>Möchten Sie unseren ausführlichen Fragebogen erhalten?</legend>
          <div class="choices" style="--n:2">
            <label class="choice"><input type="radio" name="fragebogen" value="Ja, bitte per E-Mail zusenden">Ja, bitte per E-Mail zusenden</label>
            <label class="choice"><input type="radio" name="fragebogen" value="Nein, zunächst persönliche Beratung">Nein, zunächst persönliche Beratung</label>
          </div>
          <p class="f-error" id="e-frage"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
        </fieldset>
        <div class="f-field" data-field="nachricht" data-crm-label="Ihre Nachricht oder weitere Hinweise">
          <label for="f-msg">Ihre Nachricht oder weitere Hinweise <span class="opt">(optional)</span></label>
          <textarea id="f-msg" name="nachricht" rows="4" aria-describedby="h-msg"></textarea>
          <p class="f-hint" id="h-msg">Zum Beispiel Pflegegrad, Wohnsituation oder besondere Wünsche.</p>
        </div>
        <div class="f-field" data-field="datenschutz" data-crm-label="Datenschutzeinwilligung">
          <label class="consent"><input type="checkbox" name="datenschutz" value="Ja" aria-describedby="e-ds"><span>Ich habe die <a href="#">Datenschutzerklärung</a> gelesen und stimme der Verarbeitung meiner Angaben zur Bearbeitung meiner Anfrage zu.</span></label>
          <p class="f-error" id="e-ds"><i class="ph ph-info" aria-hidden="true"></i><span></span></p>
        </div>
        <div class="hp" aria-hidden="true"><label>Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
        <input type="hidden" name="seite"><input type="hidden" name="gclid"><input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign">
        <div class="form-submit">
          <button class="btn btn-primary" type="submit" data-conversion="formular">Anfrage absenden</button>
        </div>
      </form>
      <div class="form-done" role="status">
        <i class="ph ph-check" aria-hidden="true"></i>
        <h3 tabindex="-1">Danke, Ihre Anfrage ist bei uns angekommen.</h3>
        <p>Wir melden uns persönlich bei Ihnen, so wie Sie es gewünscht haben. Wenn es eilt, rufen Sie uns gern direkt an.</p>
        <div class="hero-actions">{btn_call()}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="vorbereitung">
  <div class="wrap prep-grid">
    <div class="rise">
      <h2>Das hilft uns beim ersten Gespräch</h2>
      <p class="lead">Sie müssen nichts vorbereiten. Wenn Sie zu diesen Punkten schon etwas sagen können, finden wir schneller die passende Lösung.</p>
      <p class="prep-note">Was noch offen ist, klären wir gemeinsam.</p>
    </div>
    <ul class="prep-list" data-group>{prep_html}</ul>
  </div>
</section>

<section class="region-band visit-band" id="anfahrt">
  <div class="region-grid rise">
    <div class="region-copy visit-copy">
      <h2>Wir kommen zu Ihnen nach Hause</h2>
      <p>Persönliche Termine finden bei Ihnen zuhause statt, im Umkreis von etwa 50 km um Amberg. So lernen wir Ihre Familie und die Wohnsituation gleich richtig kennen. Weiter entfernt beraten wir Sie am Telefon und vermitteln ebenfalls.</p>
      <ul class="chip-list">{"".join(f"<li>{p.strip()}</li>" for p in PLACES.replace(" und ", ", ").split(","))}</ul>
    </div>
    <div class="office">
      <h3><i class="ph ph-clock" aria-hidden="true"></i>Erreichbarkeit</h3>
      <dl>
        <div><dt>Mo bis Do</dt><dd>9 bis 18 Uhr</dd></div>
        <div><dt>Fr und Sa</dt><dd>9 bis 12 Uhr</dd></div>
      </dl>
      <div class="btn-row">{btn_call()}</div>
    </div>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-grid">
    <div class="rise"><h2>Kurz gefragt</h2><p class="lead">Alles Weitere besprechen wir am besten am Telefon.</p></div>
    <div class="rise">{kfaq_html}</div>
  </div>
</section>
"""
    html = finalize(main, KT_CSS, "kontakt", "Kontakt: Beratung anfragen | Herzweg24 Ammerthal",
                    "Herzweg24 erreichen: Telefon 09628 7409897, WhatsApp, E-Mail oder Rückruf. Erreichbar Mo bis Do 9 bis 18 Uhr, Fr und Sa 9 bis 12 Uhr.")
    return html.replace("</body>", KT_JS, 1).replace("</body>", FORM_JS, 1)

INDEX = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Herzweg24 Startseite: Entwürfe</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="assets/css/base.css">
<style>
body { padding: 3rem 1.25rem; }
.wrap { max-width: 820px; }
h1 { font-size: 2rem; margin-bottom: .5rem; }
p { color: var(--ink-soft); }
ul { list-style: none; padding: 0; margin: 2rem 0 0; display: grid; gap: .75rem; }
a.card { display: block; padding: 1.25rem 1.5rem; border: 1px solid var(--line); border-radius: 12px; text-decoration: none; color: var(--ink); background: #fff; }
a.card strong { display: block; font-size: 1.15rem; }
a.card span { color: var(--ink-soft); font-size: 1rem; }
a.card:hover { border-color: var(--red); }
</style></head>
<body><div class="wrap">
<h1>Herzweg24: Startseite</h1>
<p>Die zusammengeführte Startseite mit euren Änderungswünschen. Darunter zum Vergleich die drei ursprünglichen Entwürfe.</p>
<ul>
<li><a class="card" href="startseite.html" style="border-color:var(--red)"><strong>Startseite (aktuelle Version)</strong><span>Zusammengeführt aus A, B und C, mit Kurzzeitpflege, Alltagsbegleitung und Infoband.</span></a></li>
<li><a class="card" href="leistungen.html"><strong>Leistungen</strong><span>24-Stunden-Betreuung, Kurzzeitbetreuung zuhause und Alltagsbegleitung.</span></a></li>
<li><a class="card" href="kosten.html"><strong>Kosten</strong><span>Preise, Zuschüsse, Rechenbeispiel und Fragen zur Abrechnung.</span></a></li>
<li><a class="card" href="ueber-uns.html"><strong>Über uns</strong><span>Team, Geschichte, Werte und Einsatzgebiet.</span></a></li>
<li><a class="card" href="betreuungskraefte.html"><strong>Betreuungskräfte</strong><span>Wer zu Ihnen kommt, rechtliche Absicherung, Freizeit, Wünsche und Wechsel.</span></a></li>
<li><a class="card" href="kontakt.html"><strong>Kontakt</strong><span>Alle Wege zu uns, Erreichbarkeit, Kontaktformular und was beim ersten Gespräch hilft.</span></a></li>
<li><a class="card" href="entwurf-a.html"><strong>Entwurf A: Geteilter Hero</strong><span>Text links auf Creme, großes Foto rechts, ruhig und warm. Schrift Figtree.</span></a></li>
<li><a class="card" href="entwurf-b.html"><strong>Entwurf B: Foto mit Karte</strong><span>Großes Foto mit weißer Textkarte, weiche Formen, Ablauf auf roter Fläche. Schrift Lexend.</span></a></li>
<li><a class="card" href="entwurf-c.html"><strong>Entwurf C: Klar und kantig</strong><span>Große Überschrift, Fotomosaik, feine Linien, eckige Formen. Schrift Albert Sans.</span></a></li>
</ul></div></body></html>
"""

if __name__ == "__main__":
    (ROOT / "entwurf-a.html").write_text(entwurf_a(), encoding="utf-8")
    (ROOT / "entwurf-b.html").write_text(entwurf_b(), encoding="utf-8")
    (ROOT / "entwurf-c.html").write_text(entwurf_c(), encoding="utf-8")
    (ROOT / "startseite.html").write_text(startseite(), encoding="utf-8")
    (ROOT / "leistungen.html").write_text(leistungen(), encoding="utf-8")
    (ROOT / "kosten.html").write_text(kosten(), encoding="utf-8")
    (ROOT / "ueber-uns.html").write_text(ueber_uns(), encoding="utf-8")
    (ROOT / "betreuungskraefte.html").write_text(betreuungskraefte(), encoding="utf-8")
    (ROOT / "kontakt.html").write_text(kontakt(), encoding="utf-8")
    (ROOT / "index.html").write_text(INDEX, encoding="utf-8")
    print("ok")
