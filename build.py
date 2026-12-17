#!/usr/bin/env python3
"""Genera le pagine statiche del sito Wrapping Creative (header/footer condivisi)."""
import pathlib
OUT = pathlib.Path(__file__).parent
V = "3"

WA = "https://wa.me/393913834154"
WAI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>'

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
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="Wrapping Creative">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Schibsted+Grotesk:wght@400..900&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="assets/site.css?v={V}">
{('<style>' + css + '</style>') if css else ''}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html" aria-label="Wrapping Creative, home"><i></i>wrapping<span>creative</span></a>
<nav aria-label="Principale">{nav}</nav>
<a class="btn" href="contatti.html">Preventivo</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
</div></header>
<div class="menu" id="menu">{mnav}<div class="btns"><a class="btn wa" href="{WA}">{WAI}WhatsApp</a><a class="btn line" href="tel:+39010311881">010 311881</a></div></div>
<main>
'''

def cta(title="Raccontaci <em>cosa</em> vuoi cambiare.", lead="Mandaci due foto e un’idea su WhatsApp: ti rispondiamo con materiali, tempi e un preventivo."):
    return f'''<section class="cta blue"><div class="wrap">
<span class="kick">Preventivo</span>
<h2 class="rv">{title}</h2>
<p class="lead rv">{lead}</p>
<div class="btns rv"><a class="btn white" href="{WA}">{WAI}Scrivici su WhatsApp</a><a class="btn line" style="color:#fff;border-color:#fff" href="contatti.html">Compila la richiesta</a></div>
</div></section>
'''

FOOT = f'''</main>
<footer class="foot"><div class="wrap">
<div class="g">
<div><a class="brand" href="index.html"><i></i>wrapping<span>creative</span></a><p>Wrapping per auto, moto, barche, flotte e interni a Genova. Da un’idea di NonSoloMusica, oltre dieci anni di car wrapping.</p></div>
<div><h4>Servizi</h4><ul><li><a href="auto-moto.html">Auto &amp; Moto</a></li><li><a href="nautica.html">Nautica</a></li><li><a href="interior.html">Interior &amp; Vetri</a></li><li><a href="ppf.html">PPF XPEL</a></li><li><a href="flotte-racing.html">Flotte &amp; Racing</a></li></ul></div>
<div><h4>Studio</h4><ul><li>Via Marcello Staglieno 6A rosso</li><li>16129 Genova</li><li><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Marcello+Staglieno+6A+16129+Genova">Apri in Google Maps</a></li></ul></div>
<div><h4>Contatti</h4><ul><li><a href="tel:+39010311881">010 311881</a></li><li><a href="{WA}">391 383 4154 · WhatsApp</a></li><li><a href="mailto:info@wrappingcreative.it">info@wrappingcreative.it</a></li><li><a href="https://www.instagram.com/wrappingcreative/">Instagram</a> · <a href="https://www.facebook.com/wrappingcreative">Facebook</a></li></ul></div>
</div>
<div class="legal"><span>© <span data-year>2026</span> NonSoloMusica Genova s.r.l. · P.IVA e C.F. 02176240998 · REA GE465812</span><span>È ora di cambiare pelle.</span></div>
</div></footer>
<a class="fwa" href="{WA}" aria-label="Scrivici su WhatsApp">{WAI}</a>
'''

def end(extra=""):
    return FOOT + extra + f'<script src="assets/site.js?v={V}"></script>\n</body>\n</html>\n'

def page(file, title, desc, search, crumb, h1, lead, visual, body, css="", btns=None, extra=""):
    b = btns or f'<a class="btn wa" href="{WA}">{WAI}Preventivo su WhatsApp</a><a class="btn line" href="lavori.html">Guarda i lavori</a>'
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
HOME_CSS = """
.hero{padding:clamp(40px,6vw,84px) 0 clamp(56px,7vw,96px)}
.hero .t{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);align-items:end;gap:22px 56px;margin-bottom:clamp(28px,4vw,44px)}
@media(max-width:900px){.hero .t{grid-template-columns:1fr}}
.hero h1{font-size:clamp(50px,7.2vw,112px);line-height:.94;letter-spacing:-.05em}
.hero h1 em{color:var(--blue)}
.hero .side{max-width:40ch}
.hero .side .btns{margin-top:24px}
#lab{display:grid;grid-template-columns:minmax(0,1fr);gap:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.stage{position:relative;padding:clamp(44px,4vw,56px) clamp(10px,2vw,28px) 10px;background:radial-gradient(120% 90% at 50% 100%,color-mix(in srgb,var(--blue) 9%,var(--card)),var(--card) 70%);border-bottom:1px solid var(--line);display:flex;flex-direction:column;justify-content:center;align-items:center}
.stage svg{width:min(100%,1020px);height:auto}
.stage .bt{position:absolute;left:18px;right:18px;bottom:14px;display:flex;justify-content:space-between;font-size:13px;color:var(--mute)}
.stage .tag{position:absolute;left:18px;top:16px;font-size:13.5px;font-weight:600;display:flex;align-items:center;gap:8px}
.stage .tag::before{content:"";width:8px;height:8px;border-radius:50%;background:#1fb855;box-shadow:0 0 0 4px #1fb85533}
.ctl{padding:clamp(20px,2.4vw,30px);display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1.1fr) minmax(0,.9fr) minmax(0,1fr);gap:22px 32px;align-items:start}
.ctl .out h3{font-size:21px;margin-bottom:12px}
.ctl label{display:block;font-size:13.5px;font-weight:600;color:var(--mute);margin-bottom:10px}
.ctl .out{border-left:1px solid var(--line);padding-left:28px}
.ctl .out b{display:block;font-size:17px;margin-bottom:14px}
.ctl .out .btn{width:100%}
.ctl small{display:block;color:var(--mute);font-size:13px;margin-top:10px}
#col{display:flex;flex-wrap:wrap;gap:8px}
@media(max-width:1080px){.ctl{grid-template-columns:1fr 1fr}}@media(max-width:620px){.ctl{grid-template-columns:1fr}.ctl .out{border-left:0;padding-left:0;border-top:1px solid var(--line);padding-top:18px}.stage{padding:40px 8px 34px}.hero .btns .btn{flex:1 1 100%}}
.why .stats{margin-bottom:clamp(48px,6vw,80px)}
.story .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(36px,6vw,96px);align-items:center}
.story .lead+.lead{margin-top:18px}
.camp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.camp div{aspect-ratio:3/4;border-radius:8px;position:relative;overflow:hidden;box-shadow:0 18px 40px #0005}
.camp div:nth-child(even){transform:translateY(28px)}
.camp span{position:absolute;left:10px;bottom:10px;padding:5px 10px;border-radius:4px;background:#111218e6;color:#efeee9;font-size:13px;font-weight:600}
@media(max-width:900px){.story .g{grid-template-columns:1fr}}
"""
svx_items = [("auto-moto.html", "m-gloss", "Car wrapping", "Totale o parziale, per un look nuovo senza riverniciare."),
             ("auto-moto.html#moto", "m-satin", "Moto wrapping", "Stile e una pellicola che protegge da graffi e urti."),
             ("nautica.html", "m-sea", "Nautica", "Materiali resistenti ad acqua, urti, usura e abrasione."),
             ("interior.html", "m-wood", "Interior design", "Arredi e locali rinnovati senza ristrutturare."),
             ("interior.html#vetri", "m-glass", "Pellicole vetri", "Per auto, barche, case, uffici e negozi."),
             ("ppf.html", "m-ppf", "PPF XPEL", "La pellicola trasparente che protegge la vernice."),
             ("flotte-racing.html", "m-van", "Veicoli commerciali", "Loghi, testi e grafiche per la flotta aziendale."),
             ("flotte-racing.html#racing", "m-race", "Auto da corsa", "Livree storiche e moderne, fino alle repliche ex-works.")]
svx = '<div class="svx">' + "".join(f'<a class="rv" href="{h}"><div class="sw {m}"></div><h3>{t}</h3><p>{d}</p><span class="go">→</span></a>' for h, m, t, d in svx_items) + "</div>"
mq = '<div class="mq" aria-label="Marchi delle pellicole che usiamo"><div>' + "".join('<span aria-hidden="' + ("true" if k else "false") + '">' + "".join(f"{b}<i></i>" for b in BRANDS) + "</span>" for k in (0, 1)) + "</div></div>"

home = head("index.html", "Wrapping Creative — Car wrapping e pellicole a Genova",
            "Wrapping Creative, Genova: car wrapping, moto, nautica, interior design, pellicole vetri, PPF XPEL, flotte e livree racing.",
            "Sito di uno studio di wrapping: car wrapping, moto, barche, arredi, pellicole per vetri, PPF e grafiche per flotte e auto da corsa. Fondo chiaro color gesso, testo nero e accento blu oltremare. In apertura un laboratorio di livree in cui si sceglie stile, colore e finitura e la pellicola viene stesa sull’auto disegnata. Elenco servizi, numeri, storia, processo, domande frequenti e preventivo via WhatsApp.",
            HOME_CSS) + f'''<section class="hero"><div class="wrap">
<div class="t"><h1>È ora di<br>cambiare <em>pelle</em>.</h1>
<div class="side"><p class="lead">Wrapping per auto, moto, barche, flotte e interni a Genova. Pellicole dei migliori marchi, applicate a mano da chi lo fa da oltre dieci anni.</p>
<div class="btns"><a class="btn wa" href="{WA}">{WAI}Preventivo su WhatsApp</a><a class="btn line" href="#servizi">I servizi</a></div></div></div>
<div id="lab">
<div class="stage"><span class="tag">Livery lab</span><span class="bt"><span>Tocca uno stile, un colore, una finitura</span><span>Illustrazione</span></span></div>
<div class="ctl">
<div><label>Stile</label><div class="chips" id="sty"></div></div>
<div><label>Colore</label><div id="col"></div></div>
<div><label>Finitura</label><div class="chips" id="fin"></div></div>
<div class="out"><h3>La tua pelle nuova</h3><b id="lab-out" aria-live="polite"></b><a class="btn wa" id="lab-wa" href="{WA}">{WAI}Chiedi questa livrea</a><small>Simulazione indicativa: il progetto vero si disegna insieme in studio.</small></div>
</div></div>
</div></section>
{mq}
<section id="servizi"><div class="wrap">
<div class="head"><div><span class="kick">Servizi</span><h2>Una pellicola per <em>ogni</em> superficie.</h2></div><p class="lead">Dalla carrozzeria allo scafo, dalla cucina alla vetrina del negozio: ogni superficie ha il suo film e il suo modo di essere posato.</p></div>
{svx}
</div></section>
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
<div class="head"><div><span class="kick">Come lavoriamo</span><h2>Dall’idea alla <em>consegna</em>.</h2></div><p class="lead">Ti seguiamo in ogni passaggio, dalla prima foto su WhatsApp all’ultimo bordo rifinito.</p></div>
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
     '<div class="fins rv">' + "".join(f'<div class="{m}"><span>{n}</span></div>' for m, n in [("m-gloss", "Lucido"), ("m-satin", "Satinato"), ("m-matte", "Opaco"), ("m-metal", "Metallizzato"), ("m-pearl", "Perlato"), ("m-chrome", "Cromo"), ("m-carbon", "Carbonio"), ("m-camo", "Camo"), ("m-race", "Grafica")]) + "</div>",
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
<div class="btns rv"><a class="btn wa" href="{WA}">{WAI}Chiedi per la tua moto</a></div></div>
<div class="fins rv" style="grid-template-columns:1fr 1fr"><div class="m-race" style="aspect-ratio:4/5"><span>Livrea</span></div><div class="m-matte" style="aspect-ratio:4/5"><span>Opaco</span></div></div>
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
.boat{background:linear-gradient(180deg,#cfe3f1 0,#e9f2f8 58%,#1c5a86 58%,#0f3f66 100%);border-radius:12px;overflow:hidden;aspect-ratio:5/3;position:relative}
.boat svg{position:absolute;left:4%;right:4%;bottom:26%;width:92%}
.boat .w{position:absolute;left:0;right:0;bottom:0;height:42%;background:repeating-linear-gradient(170deg,#ffffff14 0 3px,#0000 3px 22px)}
"""
page("nautica.html", "Wrapping nautico — Wrapping Creative Genova",
     "Wrapping per barche e yacht a Genova: pellicole resistenti ad acqua, urti, usura e abrasione, applicate anche in loco.",
     "Pagina del servizio di wrapping per barche di uno studio di Genova. Fondo chiaro e blu oltremare, illustrazione di uno scafo sul mare con una fascia colorata, elenco delle proprietà dei materiali, cosa si può rivestire e domande frequenti.",
     "Nautica", "La tua barca, con una <em>pelle</em> nuova.",
     "Scafi, sovrastrutture e interni rivestiti con materiali adesivi pensati per il mare. Applichiamo anche dove la barca si trova, senza macchinari invasivi.",
     '''<div class="boat rv" role="img" aria-label="Scafo di una barca con fascia blu sopra la linea di galleggiamento"><svg viewBox="0 0 600 200"><path d="M20,120 L560,108 C548,140 520,168 470,178 L90,182 C60,170 36,148 20,120 Z" fill="#f6f6f3"/><path d="M28,134 L556,122 C552,132 546,140 540,146 L40,150 Z" fill="#2230f0"/><path d="M60,166 L500,160 C490,170 480,176 470,178 L90,182 Z" fill="#0f1a2e"/><path d="M180,118 L210,70 L420,64 L470,110 Z" fill="#f6f6f3"/><path d="M228,104 L246,78 L400,74 L430,102 Z" fill="#1a1d24"/><path d="M250,96 L262,82 L330,80 L320,96 Z" fill="#fff" opacity=".25"/><path d="M300,64 L310,30 L322,30 L330,64 Z" fill="#d9dbe0"/></svg><div class="w"></div></div>''',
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
</div></section>
''' + cta("Che superficie vuoi <em>rinnovare</em>?"), I_CSS)

# ---------------------------------------------------------------- PPF
P_CSS = """
.hood{position:relative;aspect-ratio:5/4;border-radius:12px;overflow:hidden;background:linear-gradient(165deg,#ff7a4d 0,#e2401a 42%,#8f2006 100%)}
.hood::before{content:"";position:absolute;inset:0;background:linear-gradient(115deg,#fff0 30%,#ffffff55 42%,#fff0 54%)}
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
     "Pagina del servizio di pellicola protettiva trasparente per la vernice (PPF) di marca XPEL. Una prova interattiva su un cofano arancione: si lanciano sassolini con o senza pellicola e poi la si toglie per vedere la vernice. Elenco delle zone da proteggere, fondo chiaro e accento blu.",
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
#gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.gi{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.gv{aspect-ratio:4/3}
.car-bg{display:flex;align-items:center;padding:6%;background:radial-gradient(120% 90% at 50% 100%,color-mix(in srgb,var(--blue) 9%,var(--card)),var(--card) 70%)}
.car-bg svg{width:100%}
.gi figcaption{padding:14px 16px 16px}
.gi b{display:block;font-size:17px}.gi span{color:var(--mute);font-size:14px}
.note{font-size:14px;color:var(--mute);margin-top:-12px;margin-bottom:24px}
@media(max-width:900px){#gal{grid-template-columns:1fr 1fr}}@media(max-width:560px){#gal{grid-template-columns:1fr}}
"""
gal = [{"c": "Auto", "t": "Cambio colore completo", "f": "Oltremare lucido", "car": {"style": "solid", "color": "#2230f0", "finish": "gloss"}},
       {"c": "Racing", "t": "Livrea con numero", "f": "Grafica stampata", "car": {"style": "racing", "color": "#efeee9", "finish": "gloss"}},
       {"c": "Auto", "t": "Total black", "f": "Nero opaco", "car": {"style": "solid", "color": "#18191c", "finish": "matte"}},
       {"c": "Flotte", "t": "Furgoni aziendali", "f": "Logo e fascia", "car": {"style": "fleet", "color": "#2230f0", "finish": "satin"}},
       {"c": "Auto", "t": "Carbon look", "f": "Carbonio", "car": {"style": "carbon", "color": "#18191c", "finish": "satin"}},
       {"c": "Auto", "t": "Camo", "f": "Grigio Nardo", "car": {"style": "camo", "color": "#8e9196", "finish": "matte"}},
       {"c": "Interior", "t": "Cucina in legno", "f": "3M Di-Noc", "m": "m-wood"},
       {"c": "Interior", "t": "Bancone in marmo", "f": "Cover Styl’", "m": "m-marble"},
       {"c": "Nautica", "t": "Fascia scafo", "f": "Pellicola marina", "m": "m-sea"},
       {"c": "PPF", "t": "Frontale protetto", "f": "XPEL", "m": "m-ppf"},
       {"c": "Vetri", "t": "Vetrina negozio", "f": "Pellicola solare", "m": "m-glass"},
       {"c": "Racing", "t": "Replica livrea storica", "f": "Adesivi pre-spaziati", "car": {"style": "racing", "color": "#c8102e", "finish": "gloss"}}]
import json
(OUT / "lavori.html").write_text(head("lavori.html", "I nostri lavori — Wrapping Creative",
     "Galleria dei lavori di Wrapping Creative: auto, racing, flotte, interni, nautica, PPF e vetri.",
     "Galleria dei lavori di uno studio di wrapping, filtrabile per categoria: auto, racing, flotte, interior, nautica, PPF e vetri. Schede con anteprima disegnata e materiale usato. Fondo chiaro e accento blu oltremare.", L_CSS) + f'''<section class="ph"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a><span>/</span><span>Lavori</span></div>
<h1>I nostri <em>lavori</em>.</h1><p class="lead">Un assaggio di cosa facciamo, per categoria. Tutte le foto aggiornate sono sui nostri profili.</p>
<div class="btns"><a class="btn" href="https://www.instagram.com/wrappingcreative/">Instagram</a><a class="btn line" href="https://www.facebook.com/wrappingcreative">Facebook</a></div>
</div></section>
<section style="padding-top:clamp(40px,5vw,64px)"><div class="wrap">
<p class="note">Anteprima: le illustrazioni vanno sostituite con le foto reali dei lavori.</p>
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
     "Richiedi un preventivo a Wrapping Creative: Via Marcello Staglieno 6A rosso, Genova. Telefono 010 311881, WhatsApp 391 383 4154.",
     "Pagina contatti di uno studio di wrapping: modulo di richiesta preventivo che prepara il messaggio da inviare su WhatsApp o per email, con anteprima del testo, indirizzo dello studio, telefoni, email e profili social. Fondo chiaro e accento blu oltremare.", C_CSS) + f'''<section class="ph"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a><span>/</span><span>Contatti</span></div>
<h1>Parliamo del tuo <em>progetto</em>.</h1><p class="lead">Compila i campi: prepariamo noi il messaggio, tu lo invii su WhatsApp con le foto. Rispondiamo con materiali, tempi e preventivo.</p>
</div></section>
<section style="padding-top:clamp(48px,6vw,80px)"><div class="wrap cg">
<form class="f" id="qf" novalidate>
<div><label for="servizio">Servizio</label><select id="servizio">{"".join(f'<option data-k="{k}">{n}</option>' for k, n in opts)}</select></div>
<div><label for="mezzo">Cosa rivestiamo</label><input id="mezzo" placeholder="Es. Golf 2019, gommone 6 m, cucina"></div>
<div><label for="finitura">Finitura preferita</label><select id="finitura"><option value="">Non so ancora</option><option>Lucida</option><option>Satinata</option><option>Opaca</option><option>Carbonio</option><option>Legno, pietra o metallo</option><option>Grafica su misura</option><option>Trasparente (PPF)</option></select></div>
<div><label for="quando">Quando</label><input id="quando" placeholder="Es. entro marzo"></div>
<div class="full"><label for="nome">Nome</label><input id="nome" autocomplete="name"></div>
<div class="full"><label for="msg">Dettagli</label><textarea id="msg" placeholder="Colore, idea, foto di riferimento…"></textarea></div>
<div class="full"><label>Anteprima del messaggio</label><p class="prev" id="qf-prev" aria-live="polite"></p></div>
<div class="full btns" style="margin-top:4px"><a class="btn wa" id="qf-wa" href="{WA}">{WAI}Invia su WhatsApp</a><a class="btn line" id="qf-mail" href="mailto:info@wrappingcreative.it">Invia per email</a></div>
</form>
<div class="info">
<div><b>Studio</b><span>Via Marcello Staglieno 6A rosso<br>16129 Genova</span></div>
<div><b>Telefono</b><a href="tel:+39010311881">010 311881</a></div>
<div><b>WhatsApp</b><a href="{WA}">391 383 4154</a></div>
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
