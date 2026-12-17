#!/usr/bin/env python3
"""Genera le pagine statiche del sito Wrapping Creative (header/footer condivisi)."""
import pathlib
OUT = pathlib.Path(__file__).parent
V = "5"

WA = "tel:+39010311881"
WAI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

NAV = [("auto-moto.html", "Auto & Moto", "Wrapping totale o parziale"),
       ("nautica.html", "Nautica", "Scafi, sovrastrutture, interni"),
       ("interior.html", "Interior & Vetri", "Arredi, locali, pellicole vetri"),
       ("ppf.html", "PPF XPEL", "Protezione della vernice"),
       ("flotte-racing.html", "Flotte & Racing", "Veicoli aziendali, livree da corsa"),
       ("lavori.html", "Lavori", "Galleria per categoria"),
       ("contatti.html", "Contatti", "Preventivo e dove siamo")]

def head(file, title, desc, search, css=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{n}</a>' for h, n, _ in NAV)
    mnav = "".join(f'<a class="l" href="{h}"{" aria-current=page" if h == file else ""}>{n}<small>{s}</small></a>' for h, n, s in NAV)
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f4f3ef">
<link rel="icon" href="img/favicon.png" type="image/png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Wrapping Creative">
<meta property="og:title" content="{title}"><meta property="og:image" content="img/og.jpg"><meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Montserrat:wght@500&family=Schibsted+Grotesk:wght@400..900&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="assets/site.css?v={V}">
{('<style>' + css + '</style>') if css else ''}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html" aria-label="Wrapping Creative, home"><img src="img/logo-w-s.png" alt="" width="46" height="29"><span class="wm">Wrapping<br>Creative</span></a>
<nav aria-label="Principale">{nav}</nav>
<a class="btn" href="contatti.html">Preventivo</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
</div></header>
<div class="menu" id="menu"><nav class="ml" aria-label="Menu">{mnav}</nav><div class="mf"><a class="btn white" href="{WA}">{WAI}Chiama 010 311881</a><a class="btn line" style="color:#fff;border-color:#ffffff80" href="mailto:info@wrappingcreative.it">info@wrappingcreative.it</a><span>Via Marcello Staglieno 6A r. · Genova</span></div></div><div class="curl" hidden></div><div class="shade" hidden></div>
<main>
'''

def cta(title="Raccontaci <em>cosa</em> vuoi cambiare.", lead="Chiamaci o scrivici con due foto e un’idea: ti rispondiamo con materiali, tempi e un preventivo."):
    return f'''<section class="cta blue"><div class="wrap">
<span class="kick">Preventivo</span>
<h2 class="rv">{title}</h2>
<p class="lead rv">{lead}</p>
<div class="btns rv"><a class="btn white" href="{WA}">{WAI}Chiama 010 311881</a><a class="btn line" style="color:#fff;border-color:#fff" href="contatti.html">Compila la richiesta</a></div>
</div></section>
'''

FOOT = f'''</main>
<footer class="foot"><div class="wrap">
<div class="g">
<div><a class="brand" href="index.html" aria-label="Wrapping Creative, home"><b class="chipw"><img src="img/logo-w-s.png" alt="" width="46" height="29"></b><span class="wm">Wrapping<br>Creative</span></a><p>Wrapping per auto, moto, barche, flotte e interni a Genova. Da un’idea di NonSoloMusica, oltre dieci anni di car wrapping.</p></div>
<div><h4>Servizi</h4><ul><li><a href="auto-moto.html">Auto &amp; Moto</a></li><li><a href="nautica.html">Nautica</a></li><li><a href="interior.html">Interior &amp; Vetri</a></li><li><a href="ppf.html">PPF XPEL</a></li><li><a href="flotte-racing.html">Flotte &amp; Racing</a></li></ul></div>
<div><h4>Studio</h4><ul><li>Via Marcello Staglieno 6A rosso</li><li>16129 Genova</li><li><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Marcello+Staglieno+6A+16129+Genova">Apri in Google Maps</a></li></ul></div>
<div><h4>Contatti</h4><ul><li><a href="tel:+39010311881">010 311881</a></li><li><a href="mailto:info@wrappingcreative.it">info@wrappingcreative.it</a></li><li><a href="https://www.instagram.com/wrappingcreative/">Instagram</a> · <a href="https://www.facebook.com/wrappingcreative">Facebook</a></li></ul></div>
</div>
<div class="legal"><span>© <span data-year>2026</span> NonSoloMusica Genova s.r.l. · P.IVA e C.F. 02176240998 · REA GE465812</span><span>È ora di cambiare pelle.</span></div>
</div></footer>
<a class="fwa" href="{WA}" aria-label="Chiama 010 311881">{WAI}</a>
'''

def end(extra=""):
    return FOOT + extra + f'<script src="assets/site.js?v={V}"></script>\n</body>\n</html>\n'

def page(file, title, desc, search, crumb, h1, lead, visual, body, css="", btns=None, extra=""):
    b = btns or f'<a class="btn" href="{WA}">{WAI}Chiama 010 311881</a><a class="btn line" href="lavori.html">Guarda i lavori</a>'
    hero = f'''<section class="ph"><div class="wrap g">
<div><div class="crumb"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></div>
<h1>{h1}</h1><p class="lead">{lead}</p><div class="btns">{b}</div></div>
<div>{visual}</div>
</div></section>
'''
    (OUT / file).write_text(head(file, title, desc, search, css) + hero + body + end(extra), encoding="utf-8")

def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

BRANDS = ["3M", "3M Di-Noc", "Avery Dennison", "Hexis", "XPEL", "Inozetek", "Cover Styl’", "APA", "SolarScreen"]

# ---------------------------------------------------------------- HOME
CARS_JSON = '''[{"n":"Panamera","img":"img/panamera.jpg","mask":"img/panamera-paint.png","med":0.196,"cap":"Porsche Panamera · un nostro lavoro","alt":"Porsche Panamera nera in un porto, lavoro di Wrapping Creative","pos":"50% 94%"},{"n":"Audi S3","img":"img/audi.jpg","mask":"img/audi-paint.png","med":0.329,"cap":"Audi S3 · un nostro lavoro","alt":"Audi S3 blu opaco davanti a un murale, lavoro di Wrapping Creative","pos":"60% 80%"}]'''
HOME_CSS = """
.hero{padding:clamp(40px,6vw,84px) 0 clamp(56px,7vw,96px)}
.hero .t{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);align-items:end;gap:22px 56px;margin-bottom:clamp(28px,4vw,44px)}
@media(max-width:900px){.hero .t{grid-template-columns:1fr}}
.hero h1{font-size:clamp(46px,6.2vw,96px);line-height:.95;letter-spacing:-.05em}
.hero h1 em{color:var(--blue)}
.hero .side{max-width:40ch}
.hero .side .btns{margin-top:24px}
#studio{margin-top:clamp(8px,2vw,20px);--x:0%}
.ph-img{position:relative;width:100%;height:min(68svh,740px);min-height:440px;overflow:hidden;background:#cfd3d6}
.ph-img>img,.ph-img canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 94%}
#stu-new{clip-path:inset(0 calc(100% - var(--x)) 0 0)}
.ph-img::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(0deg,#0006,#0000 32%),linear-gradient(180deg,#0003,#0000 22%)}
.grip{position:absolute;top:0;bottom:0;left:clamp(30px,var(--x),calc(100% - 30px));width:60px;margin-left:-30px;z-index:3;cursor:ew-resize;touch-action:none;background:none;border:0;padding:0;opacity:0;transition:opacity .4s}
.ready .grip{opacity:1}.nocv .grip{display:none}
.grip::before{content:"";position:absolute;left:29px;top:0;bottom:0;width:2px;background:#fff;box-shadow:0 0 18px #fff,0 0 2px #0006}
.grip span{position:absolute;left:50%;top:50%;width:62px;height:62px;transform:translate(-50%,-50%);border-radius:50%;background:#fff;color:#121212;display:grid;place-items:center;box-shadow:0 10px 30px #0006;transition:transform .25s var(--ease)}
.grip span::before{content:"";width:8px;height:30px;border-radius:3px;background:var(--blue);box-shadow:-10px 0 0 -2px #12121255,10px 0 0 -2px #12121255}
.grip:hover span,.drag .grip span{transform:translate(-50%,-50%) scale(1.08)}
.ph-img .cap{position:absolute;right:var(--g);top:18px;z-index:2;color:#fff;font-size:14px;font-weight:600;text-shadow:0 1px 10px #0008}
.ph-img .hint{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);z-index:2;color:#fff;font-size:14px;font-weight:600;text-shadow:0 1px 10px #000a;white-space:nowrap}
.dock{display:grid;grid-template-columns:minmax(0,1fr) auto auto minmax(0,1fr);gap:20px 36px;align-items:center;padding-top:22px;padding-bottom:22px;border-bottom:1px solid var(--line)}
.dock h3{font-size:19px}.dock p{color:var(--mute);font-size:14.5px;margin-top:4px}
#stu-c{display:flex;flex-wrap:wrap;gap:8px}
.dot.orig{background:conic-gradient(#18191c 0 50%,#4a4c52 0)}
#stu-f{display:inline-flex;border:1.5px solid var(--line);border-radius:8px;padding:3px;gap:3px;transition:opacity .3s}
#stu-f.off{opacity:.35;pointer-events:none}
#stu-f button{min-height:40px;padding:0 14px;border:0;border-radius:5px;background:none;color:var(--ink);font:600 14px var(--h);cursor:pointer}
#stu-f button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.dock .row{display:flex;align-items:center;justify-content:flex-end;gap:16px;text-align:right}
.dock .row b{font-size:15.5px}
.dock .btn{min-height:46px;padding:0 18px}
.dock small{grid-column:1/-1;color:var(--mute);font-size:13px;margin-top:-8px}
@media(max-width:1180px){.dock{grid-template-columns:minmax(0,1fr) auto}.dock .row{grid-column:1/-1;justify-content:space-between;text-align:left}}
@media(max-width:820px){.ph-img{height:auto;min-height:0;aspect-ratio:4/3.3}.ph-img>img,.ph-img canvas{object-position:38% 80%}.dock{grid-template-columns:1fr}.dock .row{grid-column:auto}}
#stu-car{margin-top:10px}
.seg{display:inline-flex;border:1.5px solid var(--line);border-radius:8px;padding:3px;gap:3px}
.seg button{min-height:38px;padding:0 12px;border:0;border-radius:5px;background:none;color:var(--ink);font:600 13.5px var(--h);cursor:pointer}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.ph-img>img,.ph-img canvas{object-position:var(--pos,50% 90%)!important}
.ph-img .edge{position:absolute;top:0;bottom:0;left:var(--x);width:46px;z-index:2;pointer-events:none;opacity:0;transition:opacity .3s;
background:linear-gradient(90deg,#0000 0,#0000004d 2px,#e9ecf6 6px,#fff 16px,#c9cfe0 30px,#8f97b5 40px,#00000040 41px,#0000 46px)}
.laying .edge,.drag .edge{opacity:.92}
.laying .grip span,.drag .grip span{transform:translate(-50%,-50%) scale(1.08)}
.mos{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));grid-auto-rows:clamp(90px,10vw,150px);gap:12px}
.mos a{position:relative;overflow:hidden;border-radius:6px;background:#222;text-decoration:none;color:#fff}
.mos img{width:100%;height:100%;object-fit:cover;transition:transform 1.1s var(--ease)}
.mos a:hover img{transform:scale(1.05)}
.mos span{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 14px;background:linear-gradient(0deg,#000c,#0000);font-size:14.5px;font-weight:600}
.mos span small{display:block;font-weight:500;color:#ddd;font-size:13px}
.k1{grid-column:span 7;grid-row:span 4}.k2{grid-column:span 5;grid-row:span 2}.k3{grid-column:span 5;grid-row:span 2}.k4{grid-column:span 4;grid-row:span 3}.k5{grid-column:span 4;grid-row:span 3}.k6{grid-column:span 4;grid-row:span 3}
@media(max-width:820px){.mos{grid-template-columns:1fr 1fr;grid-auto-rows:120px}.mos a{grid-column:span 1!important;grid-row:span 2!important}.mos .k1{grid-column:span 2!important;grid-row:span 3!important}}
.man{padding:clamp(90px,12vw,180px) 0;position:relative;overflow:hidden}
.man h2{font-size:clamp(48px,7.2vw,110px);line-height:.92;letter-spacing:-.055em;max-width:12ch}
.man h2 em{color:#9aa2ff}
.man .g{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:48px;align-items:end}
.man .lead{color:#c9c8c2}
@media(max-width:860px){.man .g{grid-template-columns:1fr}}
.why .stats{margin-bottom:clamp(48px,6vw,80px)}
.story .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(36px,6vw,96px);align-items:center}
.story .lead+.lead{margin-top:18px}
.camp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.camp div{aspect-ratio:3/4;border-radius:8px;position:relative;overflow:hidden;box-shadow:0 18px 40px #0005}
.camp div:nth-child(even){transform:translateY(28px)}
.camp span{position:absolute;left:10px;bottom:10px;padding:5px 10px;border-radius:4px;background:#111218e6;color:#efeee9;font-size:13px;font-weight:600}
@media(max-width:900px){.story .g{grid-template-columns:1fr}}
"""
PH = {"Car wrapping": ' style="background:#222 url(img/audi.jpg) 38% 70%/cover"', "Nautica": ' style="background:#222 url(img/barca.jpg) 40% 50%/cover"', "Pellicole vetri": ' style="background:#222 url(img/lego.jpg) 50% 50%/cover"', "Auto da corsa": ' style="background:#222 url(img/mercedes.jpg) 50% 60%/cover"'}
svx_items = [("auto-moto.html", "m-gloss", "Car wrapping", "Totale o parziale, per un look nuovo senza riverniciare."),
             ("auto-moto.html#moto", "m-satin", "Moto wrapping", "Stile e una pellicola che protegge da graffi e urti."),
             ("nautica.html", "m-sea", "Nautica", "Materiali resistenti ad acqua, urti, usura e abrasione."),
             ("interior.html", "m-wood", "Interior design", "Arredi e locali rinnovati senza ristrutturare."),
             ("interior.html#vetri", "m-glass", "Pellicole vetri", "Per auto, barche, case, uffici e negozi."),
             ("ppf.html", "m-ppf", "PPF XPEL", "La pellicola trasparente che protegge la vernice."),
             ("flotte-racing.html", "m-van", "Veicoli commerciali", "Loghi, testi e grafiche per la flotta aziendale."),
             ("flotte-racing.html#racing", "m-race", "Auto da corsa", "Livree storiche e moderne, fino alle repliche ex-works.")]
svx = '<div class="svx">' + "".join(f'<a class="rv" href="{h}"><div class="sw {m}"{PH.get(t,"")}></div><h3>{t}</h3><p>{d}</p><span class="go">→</span></a>' for h, m, t, d in svx_items) + "</div>"
mq = '<div class="mq" aria-label="Marchi delle pellicole che usiamo"><div>' + "".join('<span aria-hidden="' + ("true" if k else "false") + '">' + "".join(f"{b}<i></i>" for b in BRANDS) + "</span>" for k in (0, 1)) + "</div></div>"

home = head("index.html", "Wrapping Creative — Car wrapping e pellicole a Genova",
            "Wrapping Creative, Genova: car wrapping, moto, nautica, interior design, pellicole vetri, PPF XPEL, flotte e livree racing.",
            "Sito di uno studio di wrapping: car wrapping, moto, barche, arredi, pellicole per vetri, PPF e grafiche per flotte e auto da corsa. Fondo chiaro color gesso, testo nero e accento blu oltremare, menu che si apre come un foglio di pellicola. In apertura la foto reale di una Porsche nera su cui si sceglie un colore e lo si stende trascinando una spatola. Elenco servizi, numeri, storia, processo, domande frequenti e preventivo per telefono o email.",
            HOME_CSS) + f'''<section class="hero" style="padding-bottom:clamp(28px,3vw,40px)"><div class="wrap">
<div class="t"><h1>È ora di cambiare <em>pelle</em>.</h1>
<div class="side"><p class="lead">Wrapping per auto, moto, barche, flotte e interni a Genova. Pellicole dei migliori marchi, applicate a mano da chi lo fa da oltre dieci anni.</p>
<div class="btns"><a class="btn" href="{WA}">{WAI}Chiama 010 311881</a><a class="btn line" href="#servizi">I servizi</a></div></div></div>
</div></section>
<section id="studio" style="padding:0">
<script type="application/json" id="stu-cars">{CARS_JSON}</script>
<div class="ph-img"><img src="img/panamera.jpg" alt="Porsche Panamera nera in un porto, lavoro di Wrapping Creative" fetchpriority="high"><canvas id="stu-old" aria-hidden="true"></canvas><canvas id="stu-new" aria-hidden="true"></canvas>
<span class="cap">Porsche Panamera · un nostro lavoro</span><span class="hint">Trascina la spatola</span><i class="edge" aria-hidden="true"></i>
<button class="grip" type="button" aria-label="Spatola: trascina o usa le frecce per stendere la pellicola"><span></span></button></div>
<div class="wrap dock"><div><h3>Stendi una pelle nuova</h3><div id="stu-car" class="seg" role="group" aria-label="Auto"></div></div>
<div id="stu-c"></div><div id="stu-f" role="group" aria-label="Finitura"></div>
<div class="row"><b id="stu-l" aria-live="polite"></b><a class="btn" href="{WA}">{WAI}Chiama</a></div><small>Simulazione sulla foto reale: colori e riflessi sono indicativi.</small></div>
{mq}
<section id="servizi"><div class="wrap">
<div class="head"><div><span class="kick">Servizi</span><h2>Una pellicola per <em>ogni</em> superficie.</h2></div><p class="lead">Dalla carrozzeria allo scafo, dalla cucina alla vetrina del negozio: ogni superficie ha il suo film e il suo modo di essere posato.</p></div>
{svx}
</div></section>
<section class="ink man"><div class="wrap g">
<h2 class="rv">Non verniciamo. <em>Vestiamo.</em></h2>
<div class="rv"><p class="lead">Una pellicola cambia il colore, protegge l’originale e se ne va quando decidi tu. Il resto è mestiere: la scelta del film, la preparazione, la mano di chi posa.</p><div class="btns"><a class="btn white" href="lavori.html">Guarda i lavori</a></div></div>
</div></section>
<section><div class="wrap">
<div class="head"><div><span class="kick">Lavori</span><h2>Fatto a <em>mano</em>.</h2></div><p class="lead">Auto, barche e vetrine uscite dal nostro studio. Altri lavori sui nostri profili Instagram e Facebook.</p></div>
<div class="mos rv">
<a class="k1" href="lavori.html"><img src="img/audi.jpg" alt="Audi S3 blu opaco" loading="lazy" style="object-position:40% 70%"><span>Audi S3<small>Blu opaco</small></span></a>
<a class="k2" href="lavori.html"><img src="img/mercedes.jpg" alt="Mercedes in cromo argento" loading="lazy"><span>Mercedes<small>Cromo argento</small></span></a>
<a class="k3" href="lavori.html"><img src="img/barca.jpg" alt="Scafo a vela con grafica rossa e bianca" loading="lazy" style="object-position:40% 45%"><span>Barca a vela<small>Grafica sullo scafo</small></span></a>
<a class="k4" href="lavori.html"><img src="img/lego.jpg" alt="Vetrine del negozio LEGO decorate" loading="lazy"><span>Vetrine LEGO Store<small>Grafiche per vetri</small></span></a>
<a class="k5" href="lavori.html"><img src="img/yamamay.jpg" alt="Vetrine Yamamay" loading="lazy" style="object-position:70% 50%"><span>Vetrine Yamamay<small>Pellicole per vetrine</small></span></a>
<a class="k6" href="lavori.html"><img src="img/panamera.jpg" alt="Porsche Panamera nera" loading="lazy" style="object-position:55% 80%"><span>Porsche Panamera<small>Nero</small></span></a>
</div></div></section>
<section class="alt why"><div class="wrap">
<div class="head"><div><span class="kick">Perché il wrapping</span><h2>Cambi tutto. <em>Rimuovi</em> quando vuoi.</h2></div></div>
<div class="stats rv"><div><b>10+</b><span>anni di esperienza nel wrapping</span></div><div><b>1–5</b><span>giorni di applicazione, secondo il lavoro</span></div><div><b>100%</b><span>rimovibile: torna la superficie originale</span></div><div><b>{len(BRANDS)}</b><span>marchi di pellicole selezionati</span></div></div>
<div class="cols two">
<div class="rv"><b>Costa meno di una verniciatura</b><p>Il prezzo dipende da dimensioni, difficoltà della superficie e tipo di pellicola, ma resta più basso di una riverniciatura.</p></div>
<div class="rv"><b>Protegge ciò che copre</b><p>Finché è applicata, la pellicola fa da scudo alla vernice o alla superficie originale. Quando la togli, la ritrovi com’era.</p></div>
<div class="rv"><b>Anche a domicilio</b><p>Per barche, arredi e locali applichiamo sul posto, senza macchinari invasivi e senza fermare la tua attività per settimane.</p></div>
<div class="rv"><b>Tempi brevi</b><p>Da uno a cinque giorni a seconda del lavoro: niente cabine di verniciatura, niente asciugature.</p></div>
</div>
</div></section>
<section class="ink story"><div class="wrap g">
<div><span class="kick">Chi siamo</span><h2 class="rv">Un lavoro artigianale. E <em>creativo</em>.</h2>
<p class="lead rv" style="margin-top:24px">Wrapping Creative nasce da un’idea di NonSoloMusica, realtà genovese con oltre dieci anni di car wrapping alle spalle. Un’azienda giovane, con mani esperte.</p>
<p class="lead rv">Per noi il wrapping è un processo artigianale, artistico e creativo: conta l’abilità di chi posa, conta il consiglio giusto sul film e sul design. Ogni prodotto lo proviamo prima di proportelo.</p>
<div class="tags rv">{"".join(f"<span>{b}</span>" for b in BRANDS)}</div></div>
<div class="camp rv" aria-label="Campionario di finiture">
<div class="m-gloss"><span>Lucido</span></div><div class="m-carbon"><span>Carbonio</span></div><div class="m-chrome"><span>Cromo</span></div>
<div class="m-wood"><span>Legno Di-Noc</span></div><div class="m-matte"><span>Opaco</span></div><div class="m-marble"><span>Marmo</span></div></div>
</div></section>
<section><div class="wrap">
<div class="head"><div><span class="kick">Come lavoriamo</span><h2>Dall’idea alla <em>consegna</em>.</h2></div><p class="lead">Ti seguiamo in ogni passaggio, dalla prima telefonata all’ultimo bordo rifinito.</p></div>
<ol class="steps rv">
<li><b>Ascolto</b><p>Ci racconti cosa vuoi ottenere, ci mandi qualche foto.</p></li>
<li><b>Film e design</b><p>Ti consigliamo pellicola, finitura e grafica adatte all’uso.</p></li>
<li><b>Preparazione</b><p>Pulizia e smontaggi dove servono, perché la posa duri.</p></li>
<li><b>Applicazione</b><p>Posa a mano, in studio o sul posto, in uno-cinque giorni.</p></li>
<li><b>Consegna</b><p>Controllo finale insieme e consigli per la manutenzione.</p></li>
</ol></div></section>
<section class="alt"><div class="wrap">
<div class="head"><div><span class="kick">Domande frequenti</span><h2>Prima di <em>cominciare</em>.</h2></div></div>
{faq([("Quanto tempo serve?", "Da uno a cinque giorni, secondo il tipo di lavoro: un tetto o una cover richiedono poco, un wrapping completo o un locale qualche giorno in più."),
      ("Quanto costa rispetto a una verniciatura?", "Meno. Il prezzo varia con la grandezza della superficie, la sua difficoltà e il tipo di pellicola: mandaci le foto e ti facciamo un preventivo preciso."),
      ("La pellicola si può togliere?", "Sì. È rimovibile e, mentre è applicata, protegge la superficie originale, che ritrovi quando la togli."),
      ("Venite anche sul posto?", "Sì, per barche, arredi, uffici e negozi possiamo applicare in loco, senza macchinari invasivi."),
      ("Che pellicole usate?", "Lavoriamo con 3M, 3M Di-Noc, Avery Dennison, Hexis, XPEL, Inozetek, Cover Styl’, APA e SolarScreen, scegliendo il film giusto per ogni uso.")])}
</div></section>
''' + cta() + end()
(OUT / "index.html").write_text(home, encoding="utf-8")

# ---------------------------------------------------------------- AUTO & MOTO
AM_CSS = """
.shot{margin:0;border-radius:12px;overflow:hidden;background:#ccc}.shot img{width:100%;aspect-ratio:4/3;object-fit:cover;object-position:45% 60%}.shot figcaption{position:absolute;left:14px;bottom:12px;color:#fff;font-size:13.5px;font-weight:600;text-shadow:0 1px 8px #000a}
.fins.mini{grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin-top:10px}.fins.mini div{border-radius:6px}.fins.mini span{font-size:11.5px;left:6px;bottom:6px;padding:3px 6px}
@media(max-width:560px){.fins.mini{grid-template-columns:repeat(3,minmax(0,1fr))}}
.fins{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.fins div{aspect-ratio:1;border-radius:8px;position:relative;overflow:hidden}
.fins span{position:absolute;left:10px;bottom:10px;padding:5px 10px;border-radius:4px;background:#111218e6;color:#efeee9;font-size:13px;font-weight:600}
.m-pearl{background:linear-gradient(135deg,#f6f1ff,#d8f1ee 40%,#f7e3ef 70%,#eef0ff)}
.m-metal{background:radial-gradient(#ffffff40 1px,#0000 1.5px) 0 0/5px 5px,linear-gradient(160deg,#5a2fb0,#2a0f66)}
.m-camo{background:radial-gradient(30% 40% at 20% 30%,#3d4a2e 98%,#0000),radial-gradient(35% 30% at 70% 60%,#202619 98%,#0000),radial-gradient(25% 35% at 45% 85%,#6f7a55 98%,#0000),#56623f}
"""
page("auto-moto.html", "Car e moto wrapping — Wrapping Creative Genova",
     "Car wrapping totale o parziale e moto wrapping a Genova con pellicole 3M, Avery Dennison, Hexis e Inozetek.",
     "Pagina del servizio di wrapping per auto e moto di uno studio di Genova. Fondo chiaro, accento blu oltremare, griglia di finiture disegnate (lucido, satinato, opaco, metallizzato, perlato, cromo, carbonio, camo), elenco dei vantaggi, sezione moto e domande frequenti.",
     "Auto &amp; Moto", "Un’auto <em>nuova</em>, senza riverniciarla.",
     "Wrapping totale o parziale con pellicole viniliche: cambi colore e carattere della tua auto o della tua moto, proteggi la vernice e torni all’originale quando vuoi.",
     '<figure class="shot sheet rv"><img src="img/audi.jpg" alt="Audi S3 blu opaco, lavoro di Wrapping Creative" style="object-position:40% 70%"><figcaption>Audi S3 blu opaco · un nostro lavoro</figcaption></figure><div class="fins mini rv">' + "".join(f'<div class="{m}"><span>{n}</span></div>' for m, n in [("m-gloss", "Lucido"), ("m-satin", "Satinato"), ("m-matte", "Opaco"), ("m-metal", "Metallizzato"), ("m-pearl", "Perlato"), ("m-chrome", "Cromo")]) + "</div>",
     f'''<section><div class="wrap">
<div class="head"><div><span class="kick">Car wrapping</span><h2>Totale o <em>parziale</em>.</h2></div><p class="lead">Si può vestire l’intera carrozzeria o solo alcuni dettagli: tetto, cofano, specchietti, montanti, tetto e spoiler a contrasto.</p></div>
<div class="cols">
<div class="rv"><b>Wrapping totale</b><p>Cambio colore completo, con le finiture che le vernici di serie spesso non offrono.</p></div>
<div class="rv"><b>Dettagli e contrasti</b><p>Tetto nero, cromature oscurate, cofano carbon look: piccoli tocchi che cambiano il carattere dell’auto.</p></div>
<div class="rv"><b>Grafiche su misura</b><p>Strisce, livree e disegni progettati con te e stampati su film di qualità.</p></div>
<div class="rv"><b>Protezione inclusa</b><p>Sotto la pellicola la vernice originale resta al riparo da sole, sporco e piccoli graffi.</p></div>
<div class="rv"><b>Valore conservato</b><p>Quando vendi l’auto puoi togliere il wrapping e ritrovare il colore d’origine.</p></div>
<div class="rv"><b>Marchi scelti</b><p>3M, Avery Dennison, Hexis e Inozetek: film che conosciamo e testiamo prima di usarli.</p></div>
</div></div></section>
<section class="ink" id="moto"><div class="wrap split">
<div><span class="kick">Moto wrapping</span><h2 class="rv">Stile e <em>protezione</em>, su due ruote.</h2>
<p class="lead rv">Serbatoio, carene e parafanghi si vestono con una pellicola che aggiunge personalità e difende la moto da graffi e piccoli urti.</p>
<ul class="pts rv"><li>Colori, grafiche e numeri di gara</li><li>Protezione dei punti più esposti</li><li>Rimovibile senza segni sulla vernice</li></ul>
<div class="btns rv"><a class="btn" href="{WA}">{WAI}Chiedi per la tua moto</a></div></div>
<figure class="shot rv" style="position:relative"><img src="img/mercedes.jpg" alt="Mercedes in cromo argento" style="aspect-ratio:3/2"><figcaption>Mercedes in cromo argento · un nostro lavoro</figcaption></figure>
</div></section>
<section class="alt"><div class="wrap">
<div class="head"><div><span class="kick">Domande</span><h2>Su auto e <em>moto</em>.</h2></div></div>
{faq([("Quanto dura un wrapping?", "Dipende dalla pellicola scelta, dall’esposizione e dalla cura: in fase di preventivo ti diciamo cosa aspettarti dal film che consigliamo."),
      ("Si rovina la vernice quando la tolgo?", "No: la pellicola è pensata per essere rimossa e, finché c’è, protegge la vernice che copre."),
      ("Quanto resto senza auto?", "Da uno a cinque giorni secondo il lavoro. Per un dettaglio basta molto meno."),
      ("Posso vedere i colori dal vivo?", "Sì, in studio a Genova trovi i campionari dei marchi che usiamo.")])}
</div></section>
''' + cta("Che colore <em>ti</em> immagini?"), AM_CSS)

# ---------------------------------------------------------------- NAUTICA
N_CSS = """
.shot{margin:0;border-radius:12px;overflow:hidden;background:#ccc}.shot img{width:100%;aspect-ratio:4/3;object-fit:cover}.shot figcaption{position:absolute;left:14px;bottom:12px;color:#fff;font-size:13.5px;font-weight:600;text-shadow:0 1px 8px #000a}
.boat{background:linear-gradient(180deg,#cfe3f1 0,#e9f2f8 58%,#1c5a86 58%,#0f3f66 100%);border-radius:12px;overflow:hidden;aspect-ratio:5/3;position:relative}
.boat svg{position:absolute;left:4%;right:4%;bottom:26%;width:92%}
.boat .w{position:absolute;left:0;right:0;bottom:0;height:42%;background:repeating-linear-gradient(170deg,#ffffff14 0 3px,#0000 3px 22px)}
"""
page("nautica.html", "Wrapping nautico — Wrapping Creative Genova",
     "Wrapping per barche e yacht a Genova: pellicole resistenti ad acqua, urti, usura e abrasione, applicate anche in loco.",
     "Pagina del servizio di wrapping per barche di uno studio di Genova. Fondo chiaro e blu oltremare, foto di uno scafo a vela con grafica rossa e bianca, elenco delle proprietà dei materiali, cosa si può rivestire e domande frequenti.",
     "Nautica", "La tua barca, con una <em>pelle</em> nuova.",
     "Scafi, sovrastrutture e interni rivestiti con materiali adesivi pensati per il mare. Applichiamo anche dove la barca si trova, senza macchinari invasivi.",
     '''<figure class="shot sheet rv"><img src="img/barca.jpg" alt="Scafo di una barca a vela con grafica rossa, bianca e grigia" style="object-position:40% 50%"><figcaption>Grafica sullo scafo · un nostro lavoro</figcaption></figure>''',
     f'''<section><div class="wrap">
<div class="head"><div><span class="kick">I materiali</span><h2>Fatti per il <em>mare</em>.</h2></div><p class="lead">Per la nautica usiamo materiali adesivi eco-sostenibili, ignifughi e resistenti ad acqua, urti, usura e abrasione.</p></div>
<div class="stats rv"><div><b>Acqua</b><span>resistenza all’ambiente marino</span></div><div><b>Urti</b><span>tiene botta in ormeggio e manovra</span></div><div><b>Usura</b><span>e abrasione nel tempo</span></div><div><b>Ignifugo</b><span>ed eco-sostenibile</span></div></div>
</div></section>
<section class="alt"><div class="wrap split">
<div><span class="kick">Cosa rivestiamo</span><h2 class="rv">Dentro e <em>fuori</em>.</h2>
<ul class="pts rv"><li>Scafo: cambio colore, fasce e grafiche</li><li>Sovrastrutture e dettagli</li><li>Interni: mobili, pannelli e piani con finiture legno, pietra o tinta</li><li>Vetri e oblò con pellicole solari</li><li>Nome e grafiche dell’imbarcazione</li></ul></div>
<div class="cols two rv" style="border-top-color:currentColor">
<div><b>In loco</b><p>Lavoriamo dove si trova la barca, senza macchinari invasivi.</p></div>
<div><b>Rimovibile</b><p>Cambi idea alla prossima stagione? La pellicola si toglie.</p></div>
<div><b>Più economico</b><p>Costa meno di una verniciatura dello scafo.</p></div>
<div><b>Protettivo</b><p>Sotto il film, il gelcoat resta al riparo.</p></div>
</div>
</div></section>
''' + cta("Pronti per la <em>stagione</em>?"), N_CSS)

# ---------------------------------------------------------------- INTERIOR & VETRI
I_CSS = """
.duo2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:clamp(40px,5vw,64px)}.duo2 figure{margin:0;position:relative;border-radius:10px;overflow:hidden}.duo2 img{width:100%;aspect-ratio:3/2;object-fit:cover}.duo2 figcaption{position:absolute;left:14px;bottom:12px;color:#fff;font-size:13.5px;font-weight:600;text-shadow:0 1px 8px #000c}@media(max-width:700px){.duo2{grid-template-columns:1fr}}
.ba{position:relative;aspect-ratio:5/4;border-radius:12px;overflow:hidden;--p:50%;user-select:none;touch-action:pan-y;background:#ddd}
.ba .kit{position:absolute;inset:0;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1.2fr;gap:6px;padding:8% 7% 7%}
.ba .kit i{border-radius:3px;box-shadow:inset 0 0 0 1px #0000001f,0 2px 0 #0000001a;position:relative}
.ba .kit i::after{content:"";position:absolute;left:50%;top:14%;width:26%;height:4px;margin-left:-13%;border-radius:2px;background:#222a;}
.ba .kit .top{grid-column:1/-1;height:14px;align-self:end;border-radius:2px}
.ba .before{background:#e9e3d6}.ba .before i{background:linear-gradient(180deg,#d9cfb8,#cdbf9f)}
.ba .after{clip-path:inset(0 0 0 var(--p))}
.ba .after{background:#f1efe9}
.ba .lb{position:absolute;top:14px;padding:6px 12px;border-radius:4px;background:#111218d9;color:#fff;font-size:13px;font-weight:600;pointer-events:none}
.ba .l{left:14px}.ba .r{right:14px}
.ba .bar{position:absolute;top:0;bottom:0;left:var(--p);width:2px;margin-left:-1px;background:#fff;pointer-events:none}
.ba .bar::after{content:"↔";position:absolute;top:50%;left:50%;width:48px;height:48px;transform:translate(-50%,-50%);border-radius:50%;background:#fff;color:#111;display:grid;place-items:center;font-size:20px;box-shadow:0 6px 20px #0005}
.ba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.after.m-wood i,.after.m-wood .top{background:repeating-linear-gradient(92deg,#8a5a34 0 7px,#9c6a40 7px 11px,#7c4e2c 11px 19px,#a37446 19px 22px)}
.after.m-marble i,.after.m-marble .top{background:radial-gradient(120% 60% at 20% 30%,#fff0 40%,#c9c7c3 41%,#fff0 43%),linear-gradient(135deg,#f6f5f2,#e2dfd8)}
.after.m-concrete i,.after.m-concrete .top{background:radial-gradient(#0000 0 1px,#0000000f 1.5px) 0 0/7px 7px,linear-gradient(160deg,#a4a29d,#8c8a85)}
.after.m-ink i,.after.m-ink .top{background:linear-gradient(180deg,#24262c,#17181c)}
.after.m-sage i,.after.m-sage .top{background:linear-gradient(180deg,#9aab94,#879a81)}
#mat{margin-top:16px}
.win{position:relative;aspect-ratio:5/4;border-radius:12px;overflow:hidden;--t:.5;background:linear-gradient(180deg,#86b8e0 0,#cfe4f3 55%,#e7e1d4 55%)}
.win .city{position:absolute;left:0;right:0;bottom:45%;height:26%;background:linear-gradient(90deg,#9aa7b5 0 8%,#0000 8% 11%,#b6c0cb 11% 22%,#0000 22% 25%,#8794a3 25% 31%,#0000 31% 36%,#a9b3bf 36% 52%,#0000 52% 55%,#909dab 55% 63%,#0000 63% 67%,#b3bcc7 67% 82%,#0000 82% 86%,#99a5b3 86%)}
.win .sun{position:absolute;right:16%;top:12%;width:64px;height:64px;border-radius:50%;background:#fff6d0;box-shadow:0 0 60px 30px #fff3c080}
.win .film{position:absolute;inset:0;background:#16202c;opacity:calc(var(--t)*.82)}
.win .fr{position:absolute;inset:0;border:16px solid #f3f1ec;box-shadow:inset 0 0 0 2px #0002}
.win .fr::after{content:"";position:absolute;top:0;bottom:0;left:50%;width:14px;margin-left:-7px;background:#f3f1ec}
.range{display:flex;align-items:center;gap:14px;margin-top:16px}
.range input{flex:1;accent-color:var(--blue);height:44px}
.range output{font-weight:700;min-width:9ch;text-align:right}
"""
page("interior.html", "Interior design wrapping e pellicole vetri — Wrapping Creative",
     "Rivestimento di arredi e locali con pellicole 3M Di-Noc e Cover Styl’, pellicole per vetri di auto, barche, case, uffici e negozi a Genova.",
     "Pagina del servizio di rivestimento d’interni e pellicole per vetri di uno studio di wrapping. Confronto prima e dopo da trascinare su una cucina disegnata, con scelta del materiale (legno, marmo, cemento, nero, salvia), e una finestra in cui si regola quanto scura è la pellicola. Fondo chiaro, accento blu oltremare.",
     "Interior &amp; Vetri", "Rinnovi gli interni, <em>senza</em> cantiere.",
     "Mobili, porte, banconi e pareti rivestiti con pellicole che imitano legno, pietra e metallo. Un’alternativa veloce ed economica alla ristrutturazione.",
     '''<div class="frame rv"><div class="ba" id="ba"><div class="before kit"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="after kit m-wood"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><span class="lb l">Prima</span><span class="lb r">Dopo · <span id="mat-n">Legno</span></span><div class="bar"></div><input type="range" min="0" max="100" value="50" aria-label="Sposta il confronto prima e dopo"></div>
<div class="chips" id="mat"><button class="chip" type="button" data-m="m-wood" aria-pressed="true"><i class="m-wood"></i>Legno</button><button class="chip" type="button" data-m="m-marble" aria-pressed="false"><i class="m-marble"></i>Marmo</button><button class="chip" type="button" data-m="m-concrete" aria-pressed="false"><i class="m-concrete"></i>Cemento</button><button class="chip" type="button" data-m="m-ink" aria-pressed="false"><i style="background:#1d1e22"></i>Nero</button><button class="chip" type="button" data-m="m-sage" aria-pressed="false"><i style="background:#8fa189"></i>Salvia</button></div>
<div class="cap"><span>Trascina per confrontare</span><span>Illustrazione</span></div></div>''',
     f'''<section><div class="wrap">
<div class="head"><div><span class="kick">Interior design</span><h2>Casa, ufficio, <em>locale</em>.</h2></div><p class="lead">Con 3M Di-Noc e Cover Styl’ vestiamo superfici lisce di ogni tipo, in loco e senza macchinari invasivi.</p></div>
<div class="cols">
<div class="rv"><b>Cucine e mobili</b><p>Ante, top e fianchi con un nuovo legno, una pietra o una tinta piena.</p></div>
<div class="rv"><b>Negozi e ristoranti</b><p>Banconi, vetrine e pareti rinnovati in pochi giorni, senza chiudere a lungo.</p></div>
<div class="rv"><b>Uffici e hotel</b><p>Porte, ascensori, reception: superfici consumate che tornano come nuove.</p></div>
</div></div></section>
<section class="alt" id="vetri"><div class="wrap split">
<div><span class="kick">Pellicole vetri</span><h2 class="rv">Luce, privacy e <em>comfort</em>.</h2>
<p class="lead rv">Pellicole per i vetri di auto, barche, appartamenti, uffici e negozi, anche SolarScreen: scegli quanto filtrare e quanto lasciar vedere.</p>
<ul class="pts rv"><li>Oscuramento vetri auto</li><li>Pellicole solari per case e uffici</li><li>Privacy e decorazione per vetrine</li><li>Vetri e oblò delle barche</li></ul></div>
<div class="frame rv"><div class="win" id="win"><div class="sun"></div><div class="city"></div><div class="film"></div><div class="fr"></div></div>
<div class="range"><input type="range" id="tint" min="0" max="100" value="50" aria-label="Quanto è scura la pellicola"><output id="tint-v">Equilibrio</output></div>
<div class="cap"><span>Muovi per scurire la pellicola</span><span>Illustrazione</span></div></div>
</div>
<div class="wrap duo2">
<figure class="rv"><img src="img/lego.jpg" alt="Vetrine del negozio LEGO con grafiche natalizie" loading="lazy"><figcaption>Vetrine LEGO Store · un nostro lavoro</figcaption></figure>
<figure class="rv"><img src="img/yamamay.jpg" alt="Vetrine Yamamay con pellicola rossa e logo" loading="lazy"><figcaption>Vetrine Yamamay · un nostro lavoro</figcaption></figure>
</div></section>
''' + cta("Che superficie vuoi <em>rinnovare</em>?"), I_CSS)

# ---------------------------------------------------------------- PPF
P_CSS = """
.hood{position:relative;aspect-ratio:5/4;border-radius:12px;overflow:hidden;background:#222 url(img/cofano.jpg) 50% 50%/cover}
.hood::before{content:"";position:absolute;inset:0;background:linear-gradient(115deg,#fff0 30%,#ffffff22 42%,#fff0 54%)}
.paint,.film{position:absolute;inset:0}
.film{background:linear-gradient(160deg,#ffffff2e,#ffffff0a);box-shadow:inset 0 0 0 2px #ffffff55;transition:transform .9s var(--ease),opacity .9s;transform-origin:100% 0}
.film.off{opacity:0;pointer-events:none}
.film.peel{transform:rotate(-14deg) translate(30%,-60%);opacity:0}
.paint i,.film i{position:absolute;width:calc(14px*var(--z));height:calc(11px*var(--z));margin:-6px 0 0 -7px;border-radius:40% 60% 50% 45%;animation:hit .35s var(--ease) both}
.paint i{background:radial-gradient(circle at 40% 40%,#f2f2f2 0 35%,#9a9a9a 36% 60%,#5a2a1a 61%);box-shadow:0 0 0 1px #0003}
.film i{background:#ffffff75;box-shadow:0 0 0 1px #ffffff40}
@keyframes hit{from{transform:scale(2.4);opacity:0}}
.ppfc{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
#ppf-msg{margin-top:14px;font-weight:600;min-height:3.2em}
"""
page("ppf.html", "PPF XPEL — Pellicola protettiva per la vernice | Wrapping Creative",
     "Paint protection film XPEL a Genova: la pellicola trasparente che protegge la vernice dell’auto da sassi e graffi.",
     "Pagina del servizio di pellicola protettiva trasparente per la vernice (PPF) di marca XPEL. Una prova interattiva sulla foto di un cofano nero: si lanciano sassolini con o senza pellicola e poi la si toglie per vedere la vernice. Elenco delle zone da proteggere, fondo chiaro e accento blu.",
     "PPF XPEL", "La vernice resta <em>com’è</em>.",
     "XPEL Paint Protection Film è una pellicola trasparente che si posa sulla carrozzeria e prende al posto della vernice sassi, graffi e sporco, anche nelle condizioni più dure.",
     '''<div class="frame rv"><div class="hood" id="ppf"><div class="paint"></div><div class="film"></div></div>
<div class="ppfc"><button class="chip" type="button" id="ppf-on" aria-pressed="true">Con PPF XPEL</button><button class="btn" type="button" id="ppf-hit">Lancia sassolini</button><button class="btn line" type="button" id="ppf-peel">Togli la pellicola</button></div>
<p id="ppf-msg" aria-live="polite">Pellicola applicata. Lancia qualche sassolino.</p>
<div class="cap"><span>Prova interattiva</span><span>Illustrazione</span></div></div>''',
     f'''<section><div class="wrap">
<div class="head"><div><span class="kick">Dove si applica</span><h2>Le zone che <em>soffrono</em> di più.</h2></div><p class="lead">Si può proteggere tutta l’auto o solo le parti più esposte: decidiamo insieme in base a come la usi.</p></div>
<div class="cols">
<div class="rv"><b>Frontale</b><p>Paraurti, cofano, parafanghi e specchietti: i primi a prendere sassi in autostrada.</p></div>
<div class="rv"><b>Punti di contatto</b><p>Soglie, maniglie, bordo del bagagliaio: dove si graffia ogni giorno.</p></div>
<div class="rv"><b>Auto completa</b><p>Per chi vuole la carrozzeria intatta, ovunque.</p></div>
<div class="rv"><b>Su wrapping o vernice</b><p>Trasparente su vernice lucida, o in versione opaca per un effetto satinato.</p></div>
<div class="rv"><b>Rimovibile</b><p>Sotto il film la vernice originale resta protetta e conserva il suo valore.</p></div>
<div class="rv"><b>Solo XPEL</b><p>Usiamo il marchio di riferimento del settore, testato prima di proportelo.</p></div>
</div></div></section>
<section class="alt"><div class="wrap">
<div class="head"><div><span class="kick">Domande</span><h2>Sul <em>PPF</em>.</h2></div></div>
{faq([("Si vede la pellicola?", "Una posa fatta bene è quasi invisibile: i bordi si nascondono dove possibile e la vernice mantiene il suo aspetto."),
      ("Posso metterla su un’auto non nuova?", "Sì: prima valutiamo lo stato della vernice e, se serve, la prepariamo."),
      ("Quanto tempo serve?", "Da uno a cinque giorni, secondo quante parti proteggiamo.")])}
</div></section>
''' + cta("Proteggi la tua <em>vernice</em>."), P_CSS)

# ---------------------------------------------------------------- FLOTTE & RACING
F_CSS = """
.van{background:var(--bg2);border-radius:12px;padding:6% 4% 4%}
.van svg{width:100%;height:auto}
.liv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.liv div{aspect-ratio:4/3;border-radius:8px;position:relative;overflow:hidden}
.liv span{position:absolute;left:10px;bottom:10px;padding:5px 10px;border-radius:4px;background:#111218e6;color:#efeee9;font-size:13px;font-weight:600}
.l1{background:linear-gradient(180deg,#f4f3ef 0 40%,#2230f0 40% 48%,#f4f3ef 48% 54%,#2230f0 54% 62%,#f4f3ef 62%)}
.l2{background:linear-gradient(115deg,#18191c 0 45%,#ff6a1f 45% 60%,#18191c 60%)}
.l3{background:radial-gradient(circle at 50% 50%,#fff 0 22%,#0000 22.5%),linear-gradient(90deg,#c8102e 0 33%,#f4f3ef 33% 66%,#1f4d3a 66%)}
.l3::after{content:"27";position:absolute;left:50%;top:50%;transform:translate(-50%,-56%);font:800 34px var(--h);letter-spacing:-2px;color:#111}
@media(max-width:700px){.liv{grid-template-columns:1fr 1fr}}
"""
page("flotte-racing.html", "Grafiche per flotte e livree racing — Wrapping Creative",
     "Grafiche per veicoli commerciali e livree per auto da corsa storiche e moderne a Genova, dagli adesivi pre-spaziati al wrapping completo.",
     "Pagina dei servizi di grafica per veicoli aziendali e di livree per auto da corsa di uno studio di wrapping. Furgone disegnato con logo e fascia blu, campioni di livree a strisce, numeri di gara, elenco dei vantaggi. Fondo chiaro e accento oltremare.",
     "Flotte &amp; Racing", "Il tuo marchio, <em>in strada</em>. E in pista.",
     "Grafiche, immagini, testi e loghi per la flotta aziendale; livree per auto da corsa storiche e moderne, dagli adesivi pre-spaziati al wrapping completo.",
     '''<div class="van rv" role="img" aria-label="Furgone aziendale con logo e fascia blu"><svg viewBox="0 0 620 300"><ellipse cx="310" cy="282" rx="290" ry="10" fill="#000" opacity=".15"/><path d="M30,250 L30,70 C30,56 40,48 54,48 L420,48 C440,48 452,56 462,70 L540,160 C560,166 588,176 592,196 L594,250 Z" fill="#fbfbf9" stroke="#0002" stroke-width="2"/><path d="M30,176 L594,176 L594,206 L30,206 Z" fill="#2230f0"/><path d="M30,206 L594,206 L594,214 L30,214 Z" fill="#1520c4"/><path d="M432,66 L470,66 L530,152 L432,152 Z" fill="#1a1d24"/><path d="M444,76 L462,76 L500,132 L444,132 Z" fill="#fff" opacity=".2"/><text x="64" y="128" font-family="Schibsted Grotesk,system-ui,sans-serif" font-weight="800" font-size="46" letter-spacing="-2" fill="#121212">IL TUO LOGO</text><text x="66" y="160" font-family="Schibsted Grotesk,system-ui,sans-serif" font-weight="600" font-size="18" fill="#62605b">servizi · telefono · sito</text><rect x="400" y="80" width="4" height="150" fill="#0002"/><circle cx="140" cy="252" r="34" fill="#121314"/><circle cx="140" cy="252" r="16" fill="#9a9ea6"/><circle cx="500" cy="252" r="34" fill="#121314"/><circle cx="500" cy="252" r="16" fill="#9a9ea6"/></svg></div>''',
     f'''<section><div class="wrap">
<div class="head"><div><span class="kick">Veicoli commerciali</span><h2>Ogni furgone è una <em>pubblicità</em>.</h2></div><p class="lead">Progettiamo e applichiamo la grafica della tua flotta: dal singolo logo sulla portiera al furgone completamente brandizzato.</p></div>
<div class="cols">
<div class="rv"><b>Coordinata</b><p>Stessa immagine su tutti i mezzi, dall’utilitaria al camion.</p></div>
<div class="rv"><b>Aggiornabile</b><p>Cambi numero, logo o servizi? La pellicola si sostituisce senza toccare la vernice.</p></div>
<div class="rv"><b>Valore di rivendita</b><p>A fine noleggio o alla vendita, il mezzo torna bianco com’era.</p></div>
</div></div></section>
<section class="ink" id="racing"><div class="wrap split">
<div><span class="kick">Auto da corsa</span><h2 class="rv">Livree storiche e <em>moderne</em>.</h2>
<p class="lead rv">Grafiche per auto da competizione e da collezione, fino alla replica fedele delle livree ex-works. Dagli adesivi pre-spaziati al wrapping completo.</p>
<ul class="pts rv"><li>Numeri di gara e sponsor</li><li>Repliche di livree d’epoca</li><li>Adesivi pre-spaziati pronti da posare</li><li>Wrapping completo per pista e show</li></ul></div>
<div class="liv rv"><div class="l1"><span>Strisce</span></div><div class="l2"><span>Moderna</span></div><div class="l3"><span>Storica</span></div><div class="m-race"><span>Fascia</span></div><div class="m-carbon"><span>Carbonio</span></div><div class="m-chrome"><span>Cromo</span></div></div>
</div></section>
''' + cta("Diamo <em>un volto</em> ai tuoi mezzi."), F_CSS)

# ---------------------------------------------------------------- LAVORI
L_CSS = """
#gal-f{margin-bottom:28px}
#gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;grid-auto-flow:dense}
.gi{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.gv{aspect-ratio:4/3}
.gi img.gv{aspect-ratio:4/3}.gi.big{grid-column:auto;grid-row:auto}img.gv{display:block;width:100%;object-fit:cover}
@media(max-width:560px){.gi.big{grid-column:auto;grid-row:auto}.gi.big .gv{height:auto;aspect-ratio:4/3}}
.gi figcaption{padding:14px 16px 16px}
.gi b{display:block;font-size:17px}.gi span{color:var(--mute);font-size:14px}
.note{font-size:14px;color:var(--mute);margin-top:-12px;margin-bottom:24px}
@media(max-width:900px){#gal{grid-template-columns:1fr 1fr}}@media(max-width:560px){#gal{grid-template-columns:1fr}}
"""
gal = [{"c": "Auto", "t": "Porsche Panamera", "f": "Nero", "img": "img/panamera.jpg"},
       {"c": "Auto", "t": "Audi S3", "f": "Blu opaco", "img": "img/audi.jpg"},
       {"c": "Auto", "t": "Mercedes", "f": "Cromo argento", "img": "img/mercedes.jpg"},
       {"c": "Nautica", "t": "Barca a vela", "f": "Grafica sullo scafo", "img": "img/barca.jpg"},
       {"c": "Vetri", "t": "Vetrine LEGO Store", "f": "Grafiche per vetri", "img": "img/lego.jpg"},
       {"c": "Vetri", "t": "Vetrine Yamamay", "f": "Pellicole per vetrine", "img": "img/yamamay.jpg"},
       {"c": "Interior", "t": "Cucina in legno", "f": "3M Di-Noc · illustrazione", "m": "m-wood"},
       {"c": "PPF", "t": "Frontale protetto", "f": "XPEL · illustrazione", "m": "m-ppf"},
       {"c": "Flotte", "t": "Furgoni aziendali", "f": "Logo e fascia · illustrazione", "m": "m-van"}]
import json
(OUT / "lavori.html").write_text(head("lavori.html", "I nostri lavori — Wrapping Creative",
     "Galleria dei lavori di Wrapping Creative: auto, racing, flotte, interni, nautica, PPF e vetri.",
     "Galleria dei lavori di uno studio di wrapping, filtrabile per categoria: auto, racing, flotte, interior, nautica, PPF e vetri. Schede con anteprima disegnata e materiale usato. Fondo chiaro e accento blu oltremare.", L_CSS) + f'''<section class="ph"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a><span>/</span><span>Lavori</span></div>
<h1>I nostri <em>lavori</em>.</h1><p class="lead">Un assaggio di cosa facciamo, per categoria. Tutte le foto aggiornate sono sui nostri profili.</p>
<div class="btns"><a class="btn" href="https://www.instagram.com/wrappingcreative/">Instagram</a><a class="btn line" href="https://www.facebook.com/wrappingcreative">Facebook</a></div>
</div></section>
<section style="padding-top:clamp(40px,5vw,64px)"><div class="wrap">
<p class="note">Le schede segnate come illustrazione vanno sostituite con foto reali.</p>
<div class="chips" id="gal-f"></div>
<div id="gal"></div>
<script type="application/json" id="gal-data">{json.dumps(gal, ensure_ascii=False)}</script>
</div></section>
''' + cta() + end(), encoding="utf-8")

# ---------------------------------------------------------------- CONTATTI
C_CSS = """
.cg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:start}
.f{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.f .full{grid-column:1/-1}
.f label{display:block;font-size:14px;font-weight:600;margin-bottom:7px}
.f input,.f select,.f textarea{width:100%;min-height:50px;padding:12px 14px;border:1.5px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);font:16px var(--h)}
.f textarea{min-height:120px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--blue)}
.prev{white-space:pre-wrap;background:var(--bg2);border-radius:8px;padding:16px;font-size:15px;color:var(--mute);margin:0}
.info{display:grid;gap:0;border-top:1.5px solid var(--ink)}
.info div{padding:20px 0;border-bottom:1px solid var(--line)}
.info b{display:block;font-size:14px;color:var(--mute);font-weight:600;margin-bottom:4px}
.info a,.info span{font-size:20px;font-weight:700;letter-spacing:-.015em;text-decoration:none}
.info a:hover{color:var(--blue)}
@media(max-width:900px){.cg{grid-template-columns:1fr}}@media(max-width:560px){.f{grid-template-columns:1fr}}
"""
opts = [("auto", "Car wrapping"), ("moto", "Moto wrapping"), ("nautica", "Wrapping nautico"), ("interior", "Interior design"), ("vetri", "Pellicole vetri"), ("ppf", "PPF XPEL"), ("flotte", "Veicoli commerciali"), ("racing", "Auto da corsa"), ("altro", "Altro")]
HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>
"""
(OUT / "contatti.html").write_text(head("contatti.html", "Contatti e preventivo — Wrapping Creative Genova",
     "Richiedi un preventivo a Wrapping Creative: Via Marcello Staglieno 6A rosso, Genova. Telefono 010 311881.",
     "Pagina contatti di uno studio di wrapping: modulo di richiesta preventivo che prepara il messaggio da inviare per email, con anteprima del testo, indirizzo dello studio, telefoni, email e profili social. Fondo chiaro e accento blu oltremare.", C_CSS) + f'''<section class="ph"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a><span>/</span><span>Contatti</span></div>
<h1>Parliamo del tuo <em>progetto</em>.</h1><p class="lead">Compila i campi: prepariamo noi il testo, tu lo invii per email con qualche foto. Oppure chiamaci allo 010 311881.</p>
</div></section>
<section style="padding-top:clamp(48px,6vw,80px)"><div class="wrap cg">
<form class="f" id="qf" novalidate>
<div><label for="servizio">Servizio</label><select id="servizio">{"".join(f'<option data-k="{k}">{n}</option>' for k, n in opts)}</select></div>
<div><label for="mezzo">Cosa rivestiamo</label><input id="mezzo" placeholder="Es. Golf 2019, gommone 6 m, cucina"></div>
<div><label for="finitura">Finitura preferita</label><select id="finitura"><option value="">Non so ancora</option><option>Lucida</option><option>Satinata</option><option>Opaca</option><option>Carbonio</option><option>Legno, pietra o metallo</option><option>Grafica su misura</option><option>Trasparente (PPF)</option></select></div>
<div><label for="quando">Quando</label><input id="quando" placeholder="Es. entro marzo"></div>
<div><label for="nome">Nome</label><input id="nome" autocomplete="name"></div><div><label for="tel">Telefono</label><input id="tel" type="tel" autocomplete="tel"></div>
<div class="full"><label for="msg">Dettagli</label><textarea id="msg" placeholder="Colore, idea, foto di riferimento…"></textarea></div>
<div class="full"><label>Anteprima del messaggio</label><p class="prev" id="qf-prev" aria-live="polite"></p></div>
<div class="full btns" style="margin-top:4px"><a class="btn" id="qf-mail" href="mailto:info@wrappingcreative.it">Invia per email</a><a class="btn line" href="{WA}">{WAI}Chiama 010 311881</a></div>
</form>
<div class="info">
<div><b>Studio</b><span>Via Marcello Staglieno 6A rosso<br>16129 Genova</span></div>
<div><b>Telefono</b><a href="tel:+39010311881">010 311881</a></div>

<div><b>Email</b><a href="mailto:info@wrappingcreative.it">info@wrappingcreative.it</a></div>
<div><b>Social</b><a href="https://www.instagram.com/wrappingcreative/">Instagram</a> · <a href="https://www.facebook.com/wrappingcreative">Facebook</a></div>
<div><b>Mappa</b><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Marcello+Staglieno+6A+16129+Genova">Apri in Google Maps →</a></div>
</div>
</div></section>
''' + end(HOT), encoding="utf-8")

# favicon
(OUT / "img").mkdir(exist_ok=True)
(OUT / "img/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M2 2h28v16L18 30H2z" fill="#2230f0"/><path d="M18 30l12-12H18z" fill="#9aa2ff"/></svg>', encoding="utf-8")
print("ok")
