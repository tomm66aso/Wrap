#!/usr/bin/env python3
"""FORM — inner pages generator (IT/EN in the same markup, toggled by html[lang])."""
import pathlib
OUT = pathlib.Path(__file__).parent
V = "16"

def T(it, en):
    return f'<span class="it">{it}</span><span class="en">{en}</span>'

NAV = [("studio.html", T("Studio", "Studio")), ("servizi.html", T("Servizi", "Services")),
       ("progetti.html", T("Progetti", "Work")), ("contatti.html", T("Contatti", "Contact"))]
ARROW = '<svg viewBox="0 0 18 18" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 14 14 4M5 4h9v9"/></svg>'

LOGO = 'F<span>O</span>RM<sup>®</sup>'
EMAIL = "t.porro@yahoo.com"
WA = "https://wa.me/393923405026"
WAI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>'

def head(path, t_it, t_en, desc, depth="", intro=True):
    nav = "".join(f'<a href="{depth}{h}"{" aria-current=page" if h == path else ""}>{n}</a>' for h, n in NAV)
    mnav = "".join(f'<a href="{depth}{h}"{" aria-current=page" if h == path else ""}><small>{i+1:02d}</small><span>{n}</span></a>' for i, (h, n) in enumerate(NAV))
    intro_html = f'<div class="intro" aria-hidden="true"><span class="flogo"><b>F</b><span>O</span><b>R</b><b>M</b><sup>®</sup></span></div>' if intro else ''
    return f"""<!doctype html>
<html lang="it" data-title-it="{t_it}" data-title-en="{t_en}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#111014"><meta name="description" content="{desc}">
<meta property="og:title" content="{t_it}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:image" content="{depth}og.png">
<title>{t_it}</title>
<link rel="icon" href="{depth}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{depth}assets/fonts/space-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{depth}assets/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{if(sessionStorage.getItem('form-intro'))document.documentElement.classList.add('seen');if(sessionStorage.getItem('form-vt')){{sessionStorage.removeItem('form-vt');document.documentElement.classList.add('vt')}}var l=localStorage.getItem('form-language');if(l)document.documentElement.lang=l}}catch(e){{}}</script>
<link rel="stylesheet" href="{depth}assets/v3.css?v={V}">
</head>
<body>
{intro_html}
<svg class="vtr" aria-hidden="true"><path/></svg>
<div class="pg">
<header class="vh">
<a class="flogo" href="{depth}index.html" aria-label="FORM home">{LOGO}</a>
<nav aria-label="Principale">{nav}</nav>
<div class="tools"><button class="lang" data-lang="it">IT</button><span>/</span><button class="lang" data-lang="en">EN</button></div>
<a class="pill" href="{depth}contatti.html">{T("Parliamone", "Let’s talk")} {ARROW}</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</header>
<nav class="mnav" aria-label="Menu mobile"><svg class="medge" aria-hidden="true"><path/></svg><i class="mbg" aria-hidden="true"></i><span class="mlbl" aria-hidden="true">Menu</span><div class="ml"><a href="{depth}index.html"{" aria-current=page" if path == "index.html" else ""}><small>00</small><span>Home</span></a>{mnav}</div><div class="mfoot"><div class="clock" data-clock><i></i><span class="where">Genova · <b data-time>--:--</b></span><span class="st" data-st></span></div><div class="mb"><a class="btn" href="{WA}">WhatsApp</a><a class="btn ghost" href="mailto:{EMAIL}">Email</a></div></div></nav>
<main>
"""

def foot(depth=""):
    return f"""</main>
<footer class="vf">
<div class="top">
<div class="say">{T("Hai un’idea?<br><em>Parliamone.</em>", "Got an idea?<br><em>Let’s talk.</em>")}<a href="mailto:{EMAIL}">{EMAIL}</a><a href="{WA}">WhatsApp · +39 392 340 5026</a></div>
<div><h4>{T("Pagine", "Pages")}</h4><ul><li><a href="{depth}index.html">Home</a></li><li><a href="{depth}studio.html">Studio</a></li><li><a href="{depth}servizi.html">{T("Servizi", "Services")}</a></li><li><a href="{depth}progetti.html">{T("Progetti", "Work")}</a></li><li><a href="{depth}contatti.html">{T("Contatti", "Contact")}</a></li></ul></div>
<div><h4>{T("Offerte", "Offers")}</h4><ul><li><a href="{depth}servizi.html#offerte">Landing page</a></li><li><a href="{depth}servizi.html#offerte">{T("Sito su misura", "Custom website")}</a></li><li><a href="{depth}servizi.html#offerte">{T("Brand + sito", "Brand + website")}</a></li><li><a href="{depth}servizi.html#offerte">{T("Prodotti digitali", "Digital products")}</a></li></ul></div>
<div><h4>{T("Progetti", "Work")}</h4><ul><li><a href="{depth}case-study/wrappiamo.html">Wrappiamo</a></li><li><a href="{depth}case-study/noi.html">Noi</a></li><li><a href="{depth}progetti.html">{T("Esperimenti", "Experiments")}</a></li></ul></div>
</div>
<div class="clock" data-clock><i></i><span class="where">Genova · <b data-time>--:--</b></span><span class="st" data-st></span></div>
<div class="huge" role="img" aria-label="FORM®"><b>F</b><span>O</span><b>R</b><b>M</b><sup>®</sup></div>
<div class="legal"><span>FORM® — © <span data-year>2026</span> · {T("Studio creativo indipendente · Italia / ovunque", "Independent creative studio · Italy / everywhere")}</span><span>{T("Non seguiamo le forme. Le creiamo.", "We don’t follow forms. We create them.")}</span></div>
</footer>
<a class="cta-fix" href="{depth}contatti.html">{T("Parliamone", "Let’s talk")} {ARROW}</a>
<a class="wa" href="{WA}" aria-label="WhatsApp">{WAI}</a>
</div>
<script src="{depth}assets/v3.js?v={V}"></script>
</body>
</html>
"""

def hero(lbl_l, lbl_r, h1, lead, idx="", vis=""):
    top = f'<div class="hg"><div><span class="lbl">{lbl_l}</span><h1>{h1}</h1></div>{vis}</div>' if vis else f'<span class="lbl">{lbl_l}</span><h1>{h1}</h1>'
    return f'''<section class="ph"><div class="in">
{top}
<div class="foot"><p class="lead">{lead}</p><div class="idx">{idx}</div></div>
</div></section>
'''

def giant(text, cls=""):
    return f'<section class="giant {cls}" aria-hidden="true"><p>{text}</p></section>'

NOIART = '<div class="glow"></div><div class="phone solo"><img src="{d}img/noi/home.webp" alt="Noi, schermata Home" loading="lazy"></div>'
WRART = '<div class="wglow"></div><div class="browser wb"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it</span></div><img src="{d}img/wr/home.webp" alt="Wrappiamo, home del sito" loading="lazy"></div><div class="phone wp"><img src="{d}img/wr/m-home.webp" alt="Wrappiamo su telefono" loading="lazy"></div>'
def wrart(d=""):
    return WRART.replace("{d}", d)
def noiart(d=""):
    return NOIART.replace("{d}", d)

def cta(depth="", h=None, p=None):
    h = h or T("Allora diamole<br><em>forma.</em>", "Then let’s give it<br><em>form.</em>")
    p = p or T("Raccontacela in due righe: ti rispondiamo con domande, una direzione e i prossimi passi.", "Tell us in two lines: we’ll reply with questions, a direction and next steps.")
    return f'''<section class="cta violet curtain"><div class="cs"><div class="in">
<span class="lbl">{T("Contatti", "Contact")}</span>
<h2 class="rv">{h}</h2>
<div class="row rv"><p>{p}</p><a class="btn" href="{depth}contatti.html">{T("Inizia da qui", "Start here")} {ARROW}</a></div>
</div><i class="lid lt" aria-hidden="true"><span>{T("Hai un’idea?", "Got an idea?")}</span></i><i class="lid lb" aria-hidden="true"><span>{T("Hai un’idea?", "Got an idea?")}</span></i></div></section>
'''

def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

def write(path, html):
    p = OUT / path
    p.parent.mkdir(exist_ok=True)
    p.write_text(html, encoding="utf-8")

MQ = '<div class="mq" aria-hidden="true"><div>' + "".join("<span>" + "".join(f"{w}<i></i>" for w in ["Strategia", "<em>Identità</em>", "Web design", "Prodotti digitali", "<em>Motion</em> &amp; 3D", "Tecnologia creativa"]) + "</span>" for _ in (0, 1)) + "</div></div>"


RINGVIZ = '<div class="hobj ringviz" aria-hidden="true"><div class="r r2"></div><div class="r"></div><div class="dot"></div></div>'
def fanviz():
    names = [T("Strategia", "Strategy"), T("Identità", "Identity"), "Web", T("Tecnologia creativa", "Creative tech"), T("Prodotti", "Products")]
    return '<div class="hobj fan" aria-hidden="true">' + "".join(f'<div class="fc" style="--i:{k}"><span>0{k+1}</span><b>{n}</b></div>' for k, n in enumerate(names)) + '</div>'
def coversviz():
    return ('<div class="hobj covers" aria-hidden="true">'
        f'<div class="cv"><div class="art wr">{wrart()}</div></div>'
        f'<div class="cv"><div class="art nreal"><div class="phone" style="position:absolute;width:52%;left:24%;top:12%"><img src="img/noi/home.webp" alt=""></div></div></div>'
        '<div class="cv"><div class="art lab"><div class="gridl"></div><div class="cube" style="width:44%"><span style="font-size:clamp(34px,4vw,64px)">F</span></div></div></div></div>')
def bcardviz():
    return (f'<div class="hobj bcard" aria-hidden="true"><div class="c"><div class="ring"></div><span class="flogo">{LOGO}</span>'
        f'<div class="k"><b>WhatsApp</b> +39 392 340 5026<br><b>Email</b> {EMAIL}<br><b>{T("Studio", "Studio")}</b> {T("Italia / ovunque", "Italy / everywhere")}</div></div></div>')

# ======================================================== STUDIO
write("studio.html", head("studio.html", "Studio — FORM®", "The studio — FORM®", "FORM è uno studio creativo indipendente: un team snello, una rete di specialisti e un metodo chiaro per dare forma a brand e prodotti digitali.") +
hero(T("Lo studio", "The studio"), "FORM® / EST. 2026",
     T("Uno studio<br>indipendente.<br><em>Per scelta.</em>", "An independent<br>studio.<br><em>By choice.</em>"),
     T("Un team snello, una rete di specialisti e un’idea chiara: la forma è una scelta strategica. Lavoriamo vicino a chi costruisce qualcosa di nuovo e trasformiamo visioni in identità, prodotti ed esperienze.",
       "A small core team, a trusted network of specialists and one clear idea: form is a strategic choice. We work closely with people building something new and turn visions into identities, products and experiences."),
     f'<a href="#principi">{T("Principi", "Principles")}</a><a href="#metodo">{T("Metodo", "Method")}</a><a href="#discipline">{T("Discipline", "Disciplines")}</a>', vis=RINGVIZ) +
f'''<section><div class="in">
<p class="big rv">{T("Piccoli per scelta. <em>Precisi</em> per metodo. Ogni progetto ha le persone giuste, non le più numerose.", "Small by choice. <em>Precise</em> by method. Every project gets the right people, not the most people.")}</p>
<div class="facts rv">
<div><b>{T("1 referente", "1 contact")}</b><span>{T("dalla prima call al lancio, senza passaggi di mano", "from the first call to launch, no hand-offs")}</span></div>
<div><b>{T("Su misura", "Tailored")}</b><span>{T("team composto intorno alla sfida, non al contrario", "a team shaped around the challenge, not the other way round")}</span></div>
<div><b>IT / EN</b><span>{T("lavoriamo in italiano e in inglese", "we work in Italian and English")}</span></div>
<div><b>{T("Ovunque", "Anywhere")}</b><span>{T("base in Italia, collaborazioni da remoto", "based in Italy, collaborating remotely")}</span></div>
</div></div></section>
{giant(T('Piccoli <span class="o">per scelta</span>.', 'Small <span class="o">by choice</span>.'))}
<section class="paper" id="principi"><div class="in">
<div class="sh"><span class="lbl">{T("Principi", "Principles")}</span><div><h2>{T("Cinque idee che<br>guidano <em>ogni</em> scelta.", "Five ideas behind<br><em>every</em> decision.")}</h2></div></div>
<div class="plist">
<article class="rv"><b>01</b><h3>{T("Prima la direzione, poi la forma", "Direction first, then form")}</h3><p>{T("Il design arriva dopo una domanda chiara: cosa deve cambiare, per chi, e perché adesso. Senza una direzione, anche la grafica migliore resta decorazione.", "Design comes after a clear question: what has to change, for whom, and why now. Without direction, even great visuals are just decoration.")}</p></article>
<article class="rv"><b>02</b><h3>{T("Meno, ma più intenzionale", "Less, but more deliberate")}</h3><p>{T("Togliamo finché resta solo ciò che serve. Ogni elemento deve guadagnarsi il suo posto: un colore, una parola, un’interazione.", "We remove until only what matters is left. Every element has to earn its place: a colour, a word, an interaction.")}</p></article>
<article class="rv"><b>03</b><h3>{T("Il design deve funzionare", "Design has to work")}</h3><p>{T("Bello e utile non sono in conflitto. Progettiamo pensando a chi userà davvero il prodotto, e misuriamo se funziona.", "Beautiful and useful aren’t in conflict. We design for the people who’ll actually use the product, and we check that it works.")}</p></article>
<article class="rv"><b>04</b><h3>{T("Tecnologia al servizio dell’idea", "Technology serves the idea")}</h3><p>{T("Codice, 3D, motion e AI sono strumenti. Li scegliamo quando rendono l’esperienza più chiara o più memorabile, non per effetto.", "Code, 3D, motion and AI are tools. We use them when they make the experience clearer or more memorable, not for show.")}</p></article>
<article class="rv"><b>05</b><h3>{T("Costruito per evolvere", "Built to evolve")}</h3><p>{T("Un brand o un prodotto non è mai finito. Consegniamo sistemi documentati che il tuo team può far crescere nel tempo.", "A brand or a product is never finished. We hand over documented systems your team can keep growing.")}</p></article>
</div></div></section>
<section id="metodo"><div class="in">
<div class="sh"><span class="lbl">{T("Metodo", "Method")}</span><div><h2>{T("Quattro fasi.<br>Nessuna <em>scatola nera</em>.", "Four phases.<br>No <em>black box</em>.")}</h2><p class="mute">{T("Ogni fase si chiude con qualcosa di concreto da vedere, discutere e approvare. Sai sempre a che punto siamo.", "Every phase ends with something concrete to see, discuss and approve. You always know where we are.")}</p></div></div>
<div class="phases">
<div class="phase rv"><span class="n">01 — {T("Ascolto", "Listen")}</span><h3>{T("Capire", "Understand")}</h3><p>{T("Contesto, persone, obiettivi e vincoli. Facciamo le domande scomode all’inizio, non alla fine.", "Context, people, goals and constraints. We ask the hard questions at the start, not the end.")}</p><ul><li>{T("Workshop iniziale", "Kick-off workshop")}</li><li>{T("Ricerca e benchmark", "Research &amp; benchmark")}</li><li>{T("Obiettivi misurabili", "Measurable goals")}</li></ul></div>
<div class="phase rv"><span class="n">02 — {T("Direzione", "Direction")}</span><h3>{T("Decidere", "Decide")}</h3><p>{T("Trasformiamo la ricerca in una direzione chiara: posizionamento, concetto, tono.", "We turn research into a clear direction: positioning, concept, tone.")}</p><ul><li>{T("Strategia e posizionamento", "Strategy &amp; positioning")}</li><li>{T("Concept creativo", "Creative concept")}</li><li>{T("Prime direzioni visive", "First visual routes")}</li></ul></div>
<div class="phase rv"><span class="n">03 — {T("Forma", "Form")}</span><h3>{T("Progettare", "Design")}</h3><p>{T("Identità, interfacce e prototipi. Iteriamo con te finché ogni dettaglio è al suo posto.", "Identity, interfaces and prototypes. We iterate with you until every detail is right.")}</p><ul><li>{T("Identità e sistema visivo", "Identity &amp; visual system")}</li><li>{T("UX / UI e prototipi", "UX / UI &amp; prototypes")}</li><li>{T("Contenuti e motion", "Content &amp; motion")}</li></ul></div>
<div class="phase rv"><span class="n">04 — {T("Lancio", "Launch")}</span><h3>{T("Costruire", "Build")}</h3><p>{T("Sviluppo, test e messa online. Poi misuriamo e miglioriamo, insieme.", "Development, testing and launch. Then we measure and improve, together.")}</p><ul><li>{T("Sviluppo front-end", "Front-end development")}</li><li>{T("Test e ottimizzazione", "Testing &amp; optimisation")}</li><li>{T("Linee guida e passaggio", "Guidelines &amp; handover")}</li></ul></div>
</div></div></section>
<section class="paper" id="discipline" style="padding-top:0"><div class="in">
<div class="sh"><span class="lbl">{T("Discipline", "Disciplines")}</span><div><h2>{T("Tutto quello che serve<br>per prendere <em>forma</em>.", "Everything it takes<br>to take <em>shape</em>.")}</h2></div></div>
<div class="tags rv"><span>{T("Strategia", "Strategy")}</span><span>Naming</span><span>Brand identity</span><span>{T("Tipografia", "Typography")}</span><span>Art direction</span><span>UX / UI</span><span>Web design</span><span>{T("Sviluppo front-end", "Front-end dev")}</span><span>Motion</span><span>3D</span><span>{T("Prodotti digitali", "Digital products")}</span><span>{T("AI e automazioni", "AI &amp; automation")}</span><span>Copywriting</span></div>
</div></section>
<section><div class="in">
<div class="sh"><span class="lbl">{T("Dal nostro ecosistema", "From our ecosystem")}</span><div><h2>{T("Progetti con una <em>ragione</em>.", "Work with a <em>reason</em>.")}</h2><p><a class="under" href="progetti.html">{T("Tutti i progetti", "All work")} ↗</a></p></div></div>
<div class="fmt" style="grid-template-columns:1fr 1fr">
<a class="art wr rv" href="case-study/wrappiamo.html" style="text-decoration:none"><div class="t"><span>WR / 001</span><span>Web</span></div>{wrart()}<div class="b"><span>Wrappiamo</span><span class="go"><b>↗</b></span></div></a>
<a class="art nreal rv" href="case-study/noi.html" style="text-decoration:none"><div class="t"><span>NOI / 002</span><span>App</span></div>{noiart()}<div class="b"><span>Noi</span><span class="go"><b>↗</b></span></div></a>
</div></div></section>
''' + cta() + foot())

# ======================================================== OFFERTE (shared)
def offer(key, name, price, desc, items, hot=False, tag=""):
    lis = "".join(f"<li>{x}</li>" for x in items)
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f'<article class="offer rv{" hot" if hot else ""}">{t}<h3>{name}</h3><div class="price"><small>{T("Prezzo di lancio", "Launch price")}</small>{price}</div><p>{desc}</p><ul>{lis}</ul><a class="btn" href="contatti.html?offerta={key}">{T("Richiedi", "Request")} {ARROW}</a></article>'

def offers_block(head_html=True):
    h = f'<div class="sh"><span class="lbl">{T("Prezzi di lancio", "Launch prices")}</span><div><h2>{T("Prezzi chiari.<br><em>Da subito.</em>", "Clear prices.<br><em>Up front.</em>")}</h2><p class="mute">{T("Sai prima quanto investi. Il preventivo finale dipende da contenuti e funzioni, e te lo scriviamo prima di iniziare.", "You know what you invest before we start. The final quote depends on content and features, and you get it in writing first.")}</p></div></div>' if head_html else ""
    return h + '<div class="offers" data-deck>' + \
        offer("landing", "Landing page", "490 €", T("Una pagina sola, pensata per convertire: un lancio, un evento, un servizio.", "One page built to convert: a launch, an event, a service."), [T("Design su misura", "Custom design"), T("Testi e struttura", "Copy &amp; structure"), T("Mobile e veloce", "Mobile-first, fast"), T("Modulo contatti e SEO base", "Contact form &amp; basic SEO")]) + \
        offer("brand-sito", T("Brand + sito", "Brand + website"), "1.190 €", T("Logo, identità e sito insieme: il modo più rapido per partire con un’immagine coerente.", "Logo, identity and website together: the fastest way to launch with a consistent image."), [T("Logo e identità visiva", "Logo &amp; visual identity"), T("Sito fino a 5 pagine", "Website up to 5 pages"), T("Mini brand book", "Mini brand book"), T("Messa online inclusa", "Launch included")], hot=True, tag=T("Consigliato", "Recommended")) + \
        offer("sito", T("Sito su misura", "Custom website"), "890 €", T("Un sito multipagina disegnato intorno al tuo brand, facile da aggiornare.", "A multi-page website designed around your brand, easy to update."), [T("Fino a 5 pagine", "Up to 5 pages"), T("Animazioni e dettagli curati", "Considered motion &amp; detail"), T("SEO tecnica e analytics", "Technical SEO &amp; analytics"), T("Bilingue su richiesta", "Bilingual on request")]) + \
        '</div><div class="minor rv">' + \
        f'<div><b>{T("Logo + identità", "Logo + identity")}</b><span>390 €</span><p>{T("Logo, palette, tipografia", "Logo, palette, typography")}</p></div>' + \
        f'<div><b>Sprint</b><span>590 €</span><p>{T("Un concept o un prototipo", "A concept or a prototype")}</p></div>' + \
        f'<div><b>{T("Prodotto digitale", "Digital product")}</b><span>{T("da 2.900 €", "from €2,900")}</span><p>{T("App o piattaforma, MVP", "App or platform, MVP")}</p></div>' + \
        f'<div><b>{T("Cura continuativa", "Ongoing care")}</b><span>{T("59 € / mese", "€59 / month")}</span><p>{T("Aggiornamenti e piccole modifiche", "Updates and small changes")}</p></div>' + \
        f'</div><p class="note">{T("Prezzi di lancio a partire da, validi per i primi progetti.", "Launch prices, starting from, valid for our first projects.")}</p>'

# ======================================================== SERVIZI
SV = [
 ("01", T("Strategia digitale", "Digital strategy"), "s1", '<div class="t"><span>01 / Strategy</span><span>FORM®</span></div><div class="w">WHY<br><em>now?</em></div><div class="ring"></div><div class="b"><span>Positioning</span><span>Roadmap</span></div>',
  T("Prima di disegnare, decidiamo. Chiariamo posizionamento, pubblico e obiettivi, e traduciamo l’ambizione in una roadmap concreta.", "Before we design, we decide. We clarify positioning, audience and goals, and turn ambition into a concrete roadmap."),
  [T("Workshop e interviste", "Workshops &amp; interviews"), T("Analisi di mercato e concorrenti", "Market &amp; competitor analysis"), T("Posizionamento e messaggi chiave", "Positioning &amp; key messages"), T("Roadmap di prodotto", "Product roadmap")],
  T("Startup in fase di lancio, aziende che cambiano direzione, prodotti che non comunicano il loro valore.", "Startups getting ready to launch, companies changing course, products that don’t communicate their value.")),
 ("02", T("Identità &amp; direzione creativa", "Identity &amp; creative direction"), "s2", '<div class="t"><span>02 / Identity</span><span>System</span></div><div class="grid"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i>f</i><i></i><i></i></div><div class="b"><span>Logo · Type · Colour</span><span>Guidelines</span></div>',
  T("Un sistema visivo riconoscibile e coerente: logo, tipografia, colore, tono di voce e regole per usarli ovunque.", "A recognisable, consistent visual system: logo, typography, colour, tone of voice and the rules to use them everywhere."),
  [T("Naming e concept di marca", "Naming &amp; brand concept"), T("Logo e sistema visivo", "Logo &amp; visual system"), T("Tipografia e palette", "Typography &amp; palette"), T("Brand book e template", "Brand book &amp; templates")],
  T("Nuovi brand, rebranding, prodotti che hanno bisogno di un carattere proprio.", "New brands, rebrands, products that need a character of their own.")),
 ("03", T("Web design &amp; sviluppo", "Web design &amp; development"), "s3", '<div class="t"><span>03 / Web</span><span>Live</span></div><div class="win"><div class="bar"><i></i><i></i><i></i></div><div class="body"><div>Hello,<br>world.</div><div></div><div></div></div></div><div class="b"><span>Design → Code</span><span>Fast</span></div>',
  T("Siti distintivi, veloci e facili da aggiornare. Dal wireframe allo sviluppo, con la stessa cura per il dettaglio.", "Distinctive, fast websites that are easy to update. From wireframe to code, with the same care for detail."),
  [T("Architettura e wireframe", "Architecture &amp; wireframes"), T("Design di interfaccia", "Interface design"), T("Sviluppo responsive e performante", "Responsive, high-performance build"), T("SEO tecnica e analytics", "Technical SEO &amp; analytics")],
  T("Brand che vogliono un sito all’altezza, landing di lancio, siti editoriali e portfolio.", "Brands that need a website to match, launch pages, editorial sites and portfolios.")),
 ("04", T("Tecnologia creativa", "Creative technology"), "lab", '<div class="t"><span>04 / Lab</span><span>3D · Motion</span></div><div class="gridl"></div><div class="cube"><span>F</span></div><div class="b"><span>Experiments</span><span>Interactive</span></div>',
  T("Motion, 3D ed esperienze interattive che rendono un’idea impossibile da dimenticare, sul web e oltre.", "Motion, 3D and interactive experiences that make an idea impossible to forget, on the web and beyond."),
  [T("Motion design e micro-interazioni", "Motion design &amp; micro-interactions"), T("3D per il web", "3D for the web"), T("Prototipi interattivi", "Interactive prototypes"), T("Esperimenti con AI", "AI experiments")],
  T("Lanci di prodotto, campagne, momenti di marca che devono farsi notare.", "Product launches, campaigns, brand moments that need to stand out.")),
 ("05", T("Prodotti digitali", "Digital products"), "nz", '<div class="t"><span>05 / Product</span><span>App</span></div><div class="sun"></div><div class="ph5"></div><div class="b"><span>UX · UI · MVP</span><span>Iterate</span></div>',
  T("App e piattaforme progettate intorno alle persone: dalla prima idea all’MVP, fino alle versioni successive.", "Apps and platforms designed around people: from first idea to MVP and the versions that follow."),
  [T("Product discovery", "Product discovery"), T("UX, flussi e prototipi", "UX, flows &amp; prototypes"), T("Design system", "Design system"), T("MVP e iterazioni", "MVP &amp; iterations")],
  T("Founder con un’idea da validare, team che vogliono rifare un prodotto esistente.", "Founders with an idea to validate, teams rebuilding an existing product.")),
]
FROM = {"01": T("Sprint di strategia da 590 €", "Strategy sprint from €590"), "02": T("Logo + identità da 390 €", "Logo + identity from €390"), "03": T("Landing da 490 € · sito da 890 €", "Landing from €490 · website from €890"), "04": T("Su preventivo", "On request"), "05": T("MVP da 2.900 €", "MVP from €2,900")}
svc_html = "".join(f'''<article class="svc" id="s{n}">
<div class="rv"><span class="lbl">{n}</span><h3>{t}</h3><p class="d">{d}</p>
<div class="cols"><div><h4>{T("Cosa include", "What’s included")}</h4><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div><div><h4>{T("Ideale per", "Best for")}</h4><p class="for">{fo}</p></div></div><p class="from">{FROM[n]}</p></div>
<div class="art {cls} rv">{art}</div>
</article>''' for n, t, cls, art, d, inc, fo in SV)
write("servizi.html", head("servizi.html", "Servizi — FORM®", "Services — FORM®", "Strategia digitale, identità, web design e sviluppo, tecnologia creativa e prodotti digitali: i servizi di FORM, studio creativo indipendente.") +
hero(T("Servizi", "Services"), T("Dall’idea alla realtà", "From idea to reality"),
     T("Diamo forma<br>alle <em>possibilità.</em>", "We give shape<br>to <em>possibilities.</em>"),
     T("Cinque competenze che lavorano come un unico sistema. Puoi chiederci una sola cosa o tutto il percorso: dalla strategia al prodotto online.", "Five capabilities working as one system. Ask us for a single piece or the whole journey: from strategy to a live product."),
     "".join(f'<a href="#s{n}">{n} {t}</a>' for n, t, *_ in SV), vis=fanviz()) +
f'<section style="padding-top:clamp(20px,3vw,40px)"><div class="in">{svc_html}</div></section>' +
giant(T('Dall’idea <span class="o">al lancio</span>.', 'From idea <span class="o">to launch</span>.')) +
f'<section id="offerte"><div class="in">{offers_block()}</div></section>' +
f'''<section class="paper"><div class="in">
<div class="sh"><span class="lbl">{T("Formati", "Formats")}</span><div><h2>{T("Tre modi per<br>lavorare <em>insieme</em>.", "Three ways to<br>work <em>together</em>.")}</h2><p class="mute">{T("Scegliamo il formato in base a quello che serve davvero, non a un pacchetto standard.", "We pick the format around what you actually need, not a standard package.")}</p></div></div>
<div class="fmt">
<article class="rv"><span class="lbl">A</span><h3>{T("Progetto", "Project")}</h3><p>{T("Un obiettivo definito, un perimetro chiaro, una consegna. Ideale per un’identità, un sito o un lancio.", "A defined goal, a clear scope, one delivery. Ideal for an identity, a website or a launch.")}</p><p class="when">{T("Fasi, tempi e costi concordati all’inizio", "Phases, timing and cost agreed up front")}</p></article>
<article class="rv"><span class="lbl">B</span><h3>Sprint</h3><p>{T("Un periodo breve e concentrato su un problema preciso: un concept, un prototipo, una nuova sezione.", "A short, focused stretch on one precise problem: a concept, a prototype, a new section.")}</p><p class="when">{T("Un obiettivo, un risultato da mostrare", "One goal, one result to show")}</p></article>
<article class="rv"><span class="lbl">C</span><h3>{T("Partnership", "Partnership")}</h3><p>{T("Diventiamo il tuo studio di riferimento: direzione creativa e design continui, al ritmo del tuo team.", "We become your go-to studio: ongoing creative direction and design, at your team’s pace.")}</p><p class="when">{T("Collaborazione continuativa, priorità condivise", "Ongoing collaboration, shared priorities")}</p></article>
</div></div></section>
<section class="paper" style="padding-top:0"><div class="in">
<div class="sh"><span class="lbl">FAQ</span><div><h2>{T("Domande <em>frequenti</em>.", "Frequently <em>asked</em>.")}</h2></div></div>
{faq([(T("Quanto costa un progetto?", "How much does a project cost?"), T("Dipende da obiettivi, perimetro e tempi. Dopo una prima conversazione ti mandiamo una proposta scritta con fasi, tempi e costi, così sai esattamente cosa aspettarti.", "It depends on goals, scope and timing. After a first conversation we send a written proposal with phases, timing and cost, so you know exactly what to expect.")),
      (T("Quanto tempo serve?", "How long does it take?"), T("Uno sprint può durare poche settimane, un’identità completa o un prodotto digitale di più. Definiamo il calendario insieme, nella proposta.", "A sprint can take a few weeks; a full identity or a digital product takes longer. We set the calendar together, in the proposal.")),
      (T("Seguite anche lo sviluppo?", "Do you handle development too?"), T("Sì. Progettiamo e sviluppiamo siti e prototipi; per prodotti più grandi lavoriamo con il tuo team tecnico o con sviluppatori della nostra rete.", "Yes. We design and build websites and prototypes; for larger products we work with your tech team or developers from our network.")),
      (T("Lavorate con startup?", "Do you work with startups?"), T("Sì, spesso. Ci piace entrare presto, quando le decisioni di posizionamento e di prodotto fanno ancora la differenza.", "Yes, often. We like to join early, while positioning and product decisions can still make a difference.")),
      (T("Cosa vi serve per partire?", "What do you need to get started?"), T("Un’idea di cosa vuoi ottenere, qualche riferimento se ce l’hai, e una persona con cui confrontarci. Al resto pensiamo insieme nel workshop iniziale.", "A sense of what you want to achieve, a few references if you have them, and one person to work with. We figure out the rest together in the kick-off.")),
      ])}
</div></section>
''' + cta() + foot())

# ======================================================== PROGETTI
write("progetti.html", head("progetti.html", "Progetti — FORM®", "Work — FORM®", "Progetti di FORM: Wrappiamo, Noi ed esperimenti di forma.") +
hero(T("Progetti", "Work"), T("Selezione 2026", "Selection 2026"),
     T("Progetti con<br>una <em>ragione</em><br>d’essere.", "Work with<br>a <em>reason</em><br>to exist."),
     T("Ogni progetto nasce da una domanda precisa. Qui raccontiamo il problema, le scelte e il sistema che abbiamo costruito per rispondere.", "Every project starts from a precise question. Here we share the problem, the choices and the system we built to answer it."), vis=coversviz()) +
f'''<section class="pidx-sec" style="padding:clamp(20px,3vw,40px) 0 0"><div class="in"><div class="pidx">
<a href="case-study/wrappiamo.html" data-prev="wr"><b>01</b><span class="nm">Wrappiamo</span><span class="ty">{T("Sito web", "Website")}</span><span class="yr">2026 ↗</span></a>
<a href="case-study/noi.html" data-prev="noi"><b>02</b><span class="nm">Noi<em>.</em></span><span class="ty">Brand · App</span><span class="yr">2026 ↗</span></a>
<a href="#lab" data-prev="lab"><b>03</b><span class="nm">{T("Esperimenti", "Experiments")}</span><span class="ty">Creative technology</span><span class="yr">{T("In corso", "Ongoing")} ↓</span></a>
</div></div>
<div class="pprev" aria-hidden="true"><div class="pv wr"><div class="art wr">{wrart()}</div></div><div class="pv noi"><div class="art nreal">{noiart()}</div></div><div class="pv lab"><div class="art lab"><div class="gridl"></div><div class="cube"><span>F</span></div></div></div></div></section>
<section style="padding-top:clamp(40px,5vw,80px)"><div class="in">
<a class="proj" href="case-study/wrappiamo.html">
<div class="art wr rv"><div class="t"><span>WR / 001</span><span>{T("Sito web — Wrapping e PPF", "Website — Wrapping &amp; PPF")}</span></div>{wrart()}<div class="b"><span>{T("Cambia colore. Proteggi tutto.", "Change colour. Protect everything.")}</span><span>2026</span></div></div>
<div class="rv"><span class="lbl">01 / {T("Sito web · Wrapping", "Website · Wrapping")}</span><h3 style="margin-top:20px">Wrap<em>piamo</em></h3>
<p class="q">{T("Come far percepire il valore artigianale di uno studio di wrapping a chi lo scopre da telefono?", "How do you make a wrapping studio’s craft felt by someone discovering it on a phone?")}</p>
<dl><dt>{T("Ambito", "Scope")}</dt><dd>{T("Web design · Sviluppo · SEO", "Web design · Development · SEO")}</dd><dt>{T("Stato", "Status")}</dt><dd>{T("Online a breve", "Launching soon")}</dd></dl>
<span class="go">Case study <b>↗</b></span></div></a>
<a class="proj" href="case-study/noi.html">
<div class="art nreal rv"><div class="t"><span>NOI / 002</span><span>Brand experience — App</span></div>{noiart()}<div class="b"><span>{T("Un universo per due", "A universe for two")}</span><span>2026</span></div></div>
<div class="rv"><span class="lbl">02 / {T("Brand experience · App", "Brand experience · App")}</span><h3 style="margin-top:20px">Noi<em>.</em></h3>
<p class="q">{T("Come creare uno spazio digitale che faccia sentire due persone più vicine, ogni giorno?", "How do you create a digital space that makes two people feel closer, every day?")}</p>
<dl><dt>{T("Ambito", "Scope")}</dt><dd>{T("Brand strategy · Identità · Product design", "Brand strategy · Identity · Product design")}</dd><dt>{T("Stato", "Status")}</dt><dd>{T("Web app attiva · store in arrivo", "Web app live · stores coming")}</dd></dl>
<span class="go">Case study <b>↗</b></span></div></a>
<div class="proj" id="lab" style="cursor:default">
<div class="art lab rv"><div class="t"><span>LAB / 003</span><span>Creative technology</span></div><div class="gridl"></div><div class="cube"><span>F</span></div><div class="b"><span>Digital matter</span><span>{T("In corso", "Ongoing")}</span></div></div>
<div class="rv"><span class="lbl">03 / Creative technology</span><h3 style="margin-top:20px">{T("Esperimenti<br>di <em>forma</em>", "Experiments<br>in <em>form</em>")}</h3>
<p class="q">{T("Il nostro laboratorio: prove di 3D, motion e interazione che poi diventano strumenti per i progetti. Il portatile della home è nato qui.", "Our lab: tests in 3D, motion and interaction that later become tools for client work. The laptop on our homepage was born here.")}</p>
<dl><dt>{T("Ambito", "Scope")}</dt><dd>3D · Motion · Web</dd><dt>{T("Tipo", "Type")}</dt><dd>{T("Ricerca interna", "Internal research")}</dd></dl></div></div>
<p class="mute rv" style="margin-top:40px;font-size:15px">{T("Progetti e concept dell’ecosistema FORM. Nuovi casi studio sono in preparazione.", "Projects and concepts from the FORM ecosystem. More case studies are on the way.")}</p>
</div></section>
{giant(T('Ogni progetto, <span class="o">una forma</span>.', 'Every project, <span class="o">a shape</span>.'))}
''' + cta() + foot())

# ======================================================== CONTATTI
TYPES = [("Brand / identità", "Brand / identity"), ("Sito web", "Website"), ("Landing page", "Landing page"), ("Prodotto digitale", "Digital product"), ("Strategia", "Strategy"), ("3D / motion", "3D / motion")]
chips = "".join(f'<label><input type="checkbox" name="tipo" value="{it}"><span>{T(it, en)}</span></label>' for it, en in TYPES)
OFFER_OPTS = "".join(f'<option value="{v}">{n}</option>' for v, n in [("", "—"), ("landing", "Landing page · 490 €"), ("sito", "Sito su misura · 890 €"), ("brand-sito", "Brand + sito · 1.190 €"), ("identita", "Logo + identità · 390 €"), ("sprint", "Sprint · 590 €"), ("prodotto", "Prodotto digitale · da 2.900 €"), ("cura", "Cura continuativa · 59 €/mese"), ("altro", "Non so ancora / Not sure yet")])
write("contatti.html", head("contatti.html", "Contatti — FORM®", "Contact — FORM®", "Racconta a FORM il tuo progetto: scrivi a t.porro@yahoo.com, su WhatsApp o compila il modulo.") +
hero(T("Contatti", "Contact"), "",
     T("Parliamo del<br>tuo <em>progetto.</em>", "Let’s talk about<br>your <em>project.</em>"),
     T("Raccontaci cosa vuoi cambiare, costruire o immaginare. Compila il modulo, scrivici su WhatsApp o per email: rispondiamo con domande, una direzione e i prossimi passi.", "Tell us what you want to change, build or imagine. Fill in the form, message us on WhatsApp or by email: we reply with questions, a direction and next steps."), vis=bcardviz()) +
f"""<section style="padding-top:clamp(48px,6vw,90px)"><div class="in cg">
<div>
<form class="cform" id="cf" novalidate>
<div class="full prog" aria-hidden="true"><span class="pn"><b data-sn>1</b> / 3</span><span class="pl" data-sl>{T("Il progetto", "The project")}</span><i><i></i></i></div>
<div class="step" data-label-it="Il progetto" data-label-en="The project">
<fieldset class="full"><legend>{T("Di cosa hai bisogno", "What do you need")}</legend><div class="chips">{chips}</div></fieldset>
<div><label for="offerta">{T("Offerta", "Offer")}</label><select id="offerta">{OFFER_OPTS}</select></div>
<div><label for="tempi">{T("Tempi", "Timing")}</label><select id="tempi"><option value="">—</option><option value="subito">{T("Il prima possibile", "As soon as possible")}</option><option value="3 mesi">{T("Nei prossimi 3 mesi", "In the next 3 months")}</option><option value="più avanti">{T("Più avanti", "Later on")}</option><option value="esploro">{T("Sto solo esplorando", "Just exploring")}</option></select></div>
<div class="full nav"><button class="btn next" type="button">{T("Avanti", "Next")} {ARROW}</button></div>
</div>
<div class="step" data-label-it="Raccontaci" data-label-en="Tell us more">
<div class="full"><label for="messaggio">{T("Il progetto", "The project")}</label><textarea id="messaggio" maxlength="5000" data-ph-it="Cosa vuoi costruire, per chi, e cosa ti piacerebbe ottenere." data-ph-en="What you want to build, for whom, and what you’d like to achieve."></textarea></div>
<div><label for="azienda">{T("Azienda o sito", "Company or website")}</label><input id="azienda" autocomplete="organization" maxlength="200"></div>
<div class="full nav"><button class="btn ghost back" type="button">← {T("Indietro", "Back")}</button><button class="btn next" type="button">{T("Avanti", "Next")} {ARROW}</button></div>
</div>
<div class="step" data-label-it="I tuoi contatti" data-label-en="Your details">
<div><label for="nome">{T("Nome *", "Name *")}</label><input id="nome" autocomplete="name" required maxlength="120"></div>
<div><label for="email">Email *</label><input id="email" type="email" autocomplete="email" required maxlength="200"></div>
<div><label for="telefono">{T("Telefono", "Phone")}</label><input id="telefono" type="tel" autocomplete="tel" maxlength="40"></div>
<div class="hp" aria-hidden="true"><label for="sito_web">Sito web</label><input id="sito_web" tabindex="-1" autocomplete="off"></div>
<div class="full nav"><button class="btn ghost back" type="button">← {T("Indietro", "Back")}</button><button class="btn" id="cf-send" type="submit">{T("Invia la richiesta", "Send request")} {ARROW}</button><p class="fmsg" id="cf-msg" role="status"></p></div>
<p class="full mute" style="font-size:13.5px">{T("Usiamo i tuoi dati solo per risponderti.", "We only use your details to reply to you.")}</p>
</div>
</form>
<div class="done" role="status"><h3>{T("Ricevuto. <em>Grazie.</em>", "Received. <em>Thank you.</em>")}</h3><p>{T("Leggiamo la tua richiesta e ti rispondiamo al più presto. Se hai fretta, scrivici su WhatsApp.", "We’ll read your request and get back to you soon. In a hurry? Message us on WhatsApp.")}</p><a class="btn" href="{WA}">WhatsApp {ARROW}</a></div>
</div>
<aside class="cside">
<div><b>WhatsApp</b><a href="{WA}">+39 392 340 5026</a></div>
<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><b>{T("Dove", "Where")}</b><span>{T("Italia / ovunque", "Italy / everywhere")}</span></div>
<div><b>{T("Lingue", "Languages")}</b><span>{T("Italiano · English", "Italian · English")}</span></div>
</aside>
</div></section>
{giant(T('Ciao<em>.</em> <span class="o">Scrivici</span>.', 'Hello<em>.</em> <span class="o">Write to us</span>.'))}
<section class="paper"><div class="in">
<div class="sh"><span class="lbl">{T("Dopo il messaggio", "After you write")}</span><div><h2>{T("Cosa succede <em>dopo</em>.", "What happens <em>next</em>.")}</h2></div></div>
<div class="next3 rv">
<div><b>01</b><h3>{T("Leggiamo", "We read")}</h3><p class="mute">{T("Leggiamo con attenzione e, se serve, ti facciamo qualche domanda per capire meglio.", "We read carefully and, if needed, ask a few questions to understand better.")}</p></div>
<div><b>02</b><h3>{T("Ci sentiamo", "We talk")}</h3><p class="mute">{T("Una call per conoscerci, parlare degli obiettivi e capire se siamo lo studio giusto per te.", "A call to get to know each other, talk goals and see if we’re the right studio for you.")}</p></div>
<div><b>03</b><h3>{T("Proposta", "Proposal")}</h3><p class="mute">{T("Ti mandiamo una proposta scritta con approccio, fasi, tempi e costi.", "We send a written proposal with approach, phases, timing and cost.")}</p></div>
</div></div></section>
""" + foot())

# ======================================================== CASE STUDIES
def case(path, t_it, t_en, desc, lbl, h1, q, art, meta, sections, palette, typespec, screens, nxt):
    d = "../"
    metas = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in meta)
    secs = "".join(f'<section{" class=" + chr(34) + c + chr(34) if c else ""}><div class="in two"><div><span class="lbl">{l}</span><h2 class="rv" style="margin-top:20px">{h}</h2></div><div class="txt rv">{b}</div></div></section>' for c, l, h, b in sections)
    sw = "".join(f'<div style="background:{bgc};color:{fg}">{n}<br>{bgc}</div>' for n, bgc, fg in palette)
    scr = "".join(f'<div class="scr rv" style="background:{bgc};color:{fg}"><span class="k">{k}</span><div class="h">{h}</div><div class="bars"><i></i><i></i><i></i></div></div>' for k, h, bgc, fg in screens)
    write(path, head(path, t_it, t_en, desc, d) + f'''<section class="ph"><div class="in">
<div class="top"><span class="lbl">{lbl}</span><a class="lbl mute" href="../progetti.html" style="text-decoration:none">← {T("Tutti i progetti", "All work")}</a></div>
<h1>{h1}</h1>
<div class="foot"><p class="lead">{q}</p><div></div></div>
<dl class="meta">{metas}</dl>
</div></section>
<section style="padding:0"><div class="in"><div class="art hero-art {art[0]}" style="margin-top:clamp(40px,5vw,70px)">{art[1]}</div></div></section>
{secs}
<section class="paper"><div class="in">
<div class="sh"><span class="lbl">{T("Sistema visivo", "Visual system")}</span><div><h2>{T("Colore e <em>carattere</em>.", "Colour and <em>character</em>.")}</h2></div></div>
<div class="sw rv">{sw}</div>
<div class="type rv">{typespec}</div>
</div></section>
<section><div class="in">
<div class="sh"><span class="lbl">{T("Esperienza", "Experience")}</span><div><h2>{T("Come si <em>usa</em>.", "How it <em>feels</em>.")}</h2></div></div>
<div class="screens">{scr}</div>
<p class="mute" style="margin-top:20px;font-size:14px">{T("Schermate di concept, non interfacce definitive.", "Concept screens, not final interfaces.")}</p>
</div></section>
<section class="violet" style="padding:0"><div class="in"><a class="nextc" href="{nxt[0]}"><div><span class="lbl">{T("Prossimo progetto", "Next project")}</span><h2 style="margin-top:16px">{nxt[1]}</h2></div><span class="go"><b>↗</b></span></a></div></section>
''' + foot(d))

d = "../"
write("case-study/wrappiamo.html", head("case-study/wrappiamo.html", "Wrappiamo — FORM® Case study", "Wrappiamo — FORM® Case study", "Wrappiamo: design e sviluppo del sito di uno studio di wrapping e PPF. Case study di FORM.", d) + f"""
<section class="ph"><div class="in">
<span class="lbl">{T("Sito web · Wrapping e PPF", "Website · Wrapping &amp; PPF")}</span>
<h1>Wrap<em>piamo</em></h1>
<div class="foot"><p class="lead">{T("Uno studio che cambia colore ad auto, barche e arredi, e li protegge con pellicole invisibili. Il sito doveva far sentire la stessa cura del lavoro in officina.", "A studio that changes the colour of cars, boats and furniture, and protects them with invisible films. The website had to convey the same care as the work in the shop.")}</p><div></div></div>
<dl class="meta"><div><dt>{T("Settore", "Sector")}</dt><dd>{T("Car wrapping · PPF", "Car wrapping · PPF")}</dd></div><div><dt>{T("Ambito", "Scope")}</dt><dd>{T("Web design · Sviluppo · SEO", "Web design · Development · SEO")}</dd></div><div><dt>{T("Pagine", "Pages")}</dt><dd>{T("8, più preventivo guidato", "8, plus a guided quote")}</dd></div><div><dt>{T("Stato", "Status")}</dt><dd>{T("Online a breve", "Launching soon")}</dd></div></dl>
</div></section>
<section class="wrband"><div class="in">
<div class="browser wrb rv" data-par=".04"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it</span></div><img src="{d}img/wr/home.webp" alt="Home del sito Wrappiamo" loading="lazy"></div>
<p class="mute" style="margin-top:18px;font-size:14px">{T("La home: una BMW viola, una frase e due azioni. Il colore è il messaggio.", "The homepage: a purple BMW, one sentence and two actions. The colour is the message.")}</p>
</div></section>
<section><div class="in two"><div><span class="lbl">{T("La sfida", "The challenge")}</span><h2>{T("Un lavoro da <em>toccare</em>, mostrato su uno schermo.", "Work you want to <em>touch</em>, shown on a screen.")}</h2></div>
<div class="txt rv"><p>{T("Nel wrapping la differenza la fanno i dettagli: un bordo rifinito, una piega pulita, un colore che cambia con la luce. I siti del settore spesso mostrano tutto allo stesso modo, con gallerie infinite e poco racconto.", "In wrapping, details make the difference: a finished edge, a clean fold, a colour that shifts with the light. Sites in this field often show everything the same way, with endless galleries and little story.")}</p>
<p>{T("Serviva un sito che facesse capire in pochi secondi cosa fa lo studio, e che portasse a una richiesta di preventivo senza attriti.", "The site needed to explain in seconds what the studio does, and lead to a quote request without friction.")}</p></div></div></section>
<section class="wrdark"><div class="in">
<div class="sh"><span class="lbl">{T("Le pagine", "The pages")}</span><div><h2>{T("Un servizio, <em>una pagina</em>.", "One service, <em>one page</em>.")}</h2><p class="mute">{T("Car wrapping, PPF, nautica e interni hanno ognuno la propria pagina, con una foto vera e una frase sola. Poi il campionario colori e i lavori.", "Car wrapping, PPF, marine and interiors each have their own page, with a real photo and a single sentence. Then the colour samples and the work.")}</p></div></div>
<div class="wgrid">
<figure class="rv"><div class="browser"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it/car-wrapping</span></div><img src="{d}img/wr/car-wrapping.webp" alt="Pagina Car wrapping" loading="lazy"></div><figcaption>Car wrapping</figcaption></figure>
<figure class="rv"><div class="browser"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it/ppf</span></div><img src="{d}img/wr/ppf.webp" alt="Pagina PPF" loading="lazy"></div><figcaption>PPF</figcaption></figure>
<figure class="rv"><div class="browser"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it/lavori</span></div><img src="{d}img/wr/lavori.webp" alt="Pagina Lavori" loading="lazy"></div><figcaption>{T("Lavori", "Work")}</figcaption></figure>
<figure class="rv"><div class="browser"><div class="bb"><i></i><i></i><i></i><span>wrappiamo.it/preventivo</span></div><img src="{d}img/wr/preventivo.webp" alt="Preventivo guidato" loading="lazy"></div><figcaption>{T("Preventivo in un minuto", "One-minute quote")}</figcaption></figure>
</div></div></section>
<section class="wrdark" style="padding-top:0"><div class="in">
<div class="sh"><span class="lbl">Mobile</span><div><h2>{T("Pensato per il <em>pollice</em>.", "Built for the <em>thumb</em>.")}</h2><p class="mute">{T("La maggior parte dei clienti arriva da Instagram, quindi da telefono. Ogni pagina parte da lì.", "Most clients arrive from Instagram, so on a phone. Every page starts there.")}</p></div></div>
<div class="wphones">
<figure class="rv"><div class="phone" data-par=".05"><img src="{d}img/wr/m-home.webp" alt="Home su telefono" loading="lazy"></div><figcaption>Home</figcaption></figure>
<figure class="rv"><div class="phone" data-par=".03"><img src="{d}img/wr/m-lavori.webp" alt="Lavori su telefono" loading="lazy"></div><figcaption>{T("Lavori", "Work")}</figcaption></figure>
</div></div></section>
<section class="paper wrsys"><div class="in">
<div class="sh"><span class="lbl">{T("Sistema visivo", "Visual system")}</span><div><h2>{T("Nero officina, <em>rosso</em> segnale.", "Workshop black, signal <em>red</em>.")}</h2><p class="mute">{T("Fondi scuri per far risaltare le vernici, un rosso deciso solo per le azioni, e un unico carattere, Archivo, in tutti i pesi.", "Dark grounds to make the paint stand out, a bold red only for actions, and a single typeface, Archivo, in every weight.")}</p></div></div>
<div class="sw rv"><div style="background:#0a0a0b;color:#f2ede6">{T("Fondo", "Ground")}<br>#0A0A0B</div><div style="background:#1b1b1e;color:#f2ede6">{T("Superficie", "Surface")}<br>#1B1B1E</div><div style="background:#be0e1f;color:#f2ede6">{T("Azione", "Action")}<br>#BE0E1F</div><div style="background:#f2ede6;color:#0a0a0b;box-shadow:inset 0 0 0 1px #0000001a">{T("Testo", "Text")}<br>#F2EDE6</div></div>
<div class="type rv"><div style="background:#0a0a0b;color:#f2ede6"><span class="lbl" style="color:#a29e99">Archivo</span><span style="font:800 clamp(48px,6.4vw,110px)/.92 'Archivo',var(--display);letter-spacing:-.04em">{T("Cambia colore.<br><span style='color:#a29e99'>Proteggi tutto.</span>", "Change colour.<br><span style='color:#a29e99'>Protect everything.</span>")}</span></div>
<div style="background:#be0e1f;color:#f2ede6"><span class="lbl" style="color:#f2ede6">{T("Tono", "Tone")}</span><span style="font-size:clamp(18px,1.6vw,24px);line-height:1.5">{T("Frasi brevi, verbi diretti. Niente gergo tecnico: il cliente deve capire cosa ottiene, non come si posa una pellicola.", "Short sentences, direct verbs. No jargon: clients should understand what they get, not how a film is applied.")}</span></div></div>
</div></section>
<section><div class="in two"><div><span class="lbl">{T("Il risultato", "The outcome")}</span><h2>{T("Dal colore al <em>preventivo</em>, in un minuto.", "From colour to <em>quote</em>, in a minute.")}</h2></div>
<div class="txt rv"><p>{T("Un sito multipagina veloce, ottimizzato per Google e pensato per il telefono, con un preventivo guidato in quattro domande che prepara il messaggio da mandare allo studio.", "A fast multi-page site, optimised for Google and designed for phones, with a guided four-question quote that prepares the message to send to the studio.")}</p>
<p>{T("Il sito va online a breve.", "The site launches soon.")}</p></div></div></section>
<section class="violet" style="padding:0"><div class="in"><a class="nextc" href="noi.html"><div><span class="lbl">{T("Prossimo progetto", "Next project")}</span><h2>Noi<em>.</em></h2></div><span class="go"><b>↗</b></span></a></div></section>
""" + foot(d))

d = "../"
write("case-study/noi.html", head("case-study/noi.html", "Noi — FORM® Case study", "Noi — FORM® Case study", "Noi: brand, sito e prodotto per l’app privata delle coppie. Case study di FORM.", d) + f"""
<section class="ph"><div class="in">
<span class="lbl">{T("Brand experience · Prodotto digitale", "Brand experience · Digital product")}</span>
<h1>Noi<em>.</em></h1>
<div class="foot"><p class="lead">{T("Un piccolo universo da condividere in due: l’app privata dove una coppia costruisce il proprio domani, custodisce i ricordi e scrive lettere da aprire un giorno.", "A small universe for two: the private app where a couple builds its future, keeps its memories and writes letters to open one day.")}</p><div class="idx"><a href="../progetti.html">← {T("Tutti i progetti", "All work")}</a></div></div>
<dl class="meta"><div><dt>{T("Settore", "Sector")}</dt><dd>{T("Relazioni · Consumer app", "Relationships · Consumer app")}</dd></div><div><dt>{T("Ambito", "Scope")}</dt><dd>{T("Brand, sito, prodotto", "Brand, website, product")}</dd></div><div><dt>{T("Piattaforme", "Platforms")}</dt><dd>Web app · iOS · Android</dd></div><div><dt>{T("Stato", "Status")}</dt><dd>{T("Web app attiva · store in arrivo", "Web app live · stores coming")}</dd></div></dl>
</div></section>
<section class="cream band"><div class="in">
<div class="browser rv" data-par=".04"><div class="bb"><i></i><i></i><i></i><span>noiloveapp.it</span></div><img src="{d}img/noi/site.webp" alt="Home del sito di Noi" loading="lazy"></div>
<p class="mute" style="margin-top:18px;font-size:14px">{T("Il sito di lancio: lista d’attesa, programma Prima Pagina e racconto del prodotto.", "The launch site: waitlist, the Prima Pagina programme and the product story.")}</p>
</div></section>
<section><div class="in two"><div><span class="lbl">{T("La sfida", "The challenge")}</span><h2>{T("Uno spazio <em>solo vostro</em>.", "A space that’s <em>only yours</em>.")}</h2></div>
<div class="txt rv"><p>{T("Le app per coppie spesso sembrano strumenti: calendari, liste, promemoria. Mancava un luogo caldo e personale, da aprire con piacere, che parlasse davvero di “noi”.", "Couple apps often feel like tools: calendars, lists, reminders. What was missing was a warm, personal place, a joy to open, that truly spoke of “us”.")}</p>
<p>{T("La sfida era tenere insieme intimità e semplicità: tante funzioni, nessuna fatica.", "The challenge was to hold intimacy and simplicity together: many features, no effort.")}</p></div></div></section>
<section class="cream"><div class="in">
<div class="sh"><span class="lbl">{T("Il prodotto", "The product")}</span><div><h2>{T("Quattro stanze, <em>una casa</em>.", "Four rooms, <em>one home</em>.")}</h2><p class="mute">{T("Home, Futuro, Storia e Capsula: ogni sezione ha un compito chiaro e lo stesso tono. Qui con la coppia di esempio, Luca e Stella.", "Home, Future, Story and Capsule: each section has one clear job and the same tone. Shown here with the sample couple, Luca and Stella.")}</p></div></div>
<div class="phones">
<figure class="rv"><div class="phone" data-par=".05"><img src="{d}img/noi/home.webp" alt="Home" loading="lazy"></div><figcaption>Home</figcaption></figure>
<figure class="rv"><div class="phone" data-par=".04"><img src="{d}img/noi/future.webp" alt="Il nostro futuro" loading="lazy"></div><figcaption>{T("Futuro", "Future")}</figcaption></figure>
<figure class="rv"><div class="phone" data-par=".06"><img src="{d}img/noi/story.webp" alt="La nostra storia" loading="lazy"></div><figcaption>{T("Storia", "Story")}</figcaption></figure>
<figure class="rv"><div class="phone" data-par=".03"><img src="{d}img/noi/capsule.webp" alt="Capsula del tempo" loading="lazy"></div><figcaption>{T("Capsula", "Capsule")}</figcaption></figure>
</div></div></section>
<section class="cream" style="padding-top:0"><div class="in">
<div class="sh"><span class="lbl">{T("Dettagli", "Details")}</span><div><h2>{T("Il diavolo sta nei <em>dettagli</em>.", "The devil is in the <em>details</em>.")}</h2></div></div>
<div class="zoom">
<figure class="rv"><img src="{d}img/noi/detail-days.webp" alt="" loading="lazy"><figcaption>{T("Il contatore dei giorni insieme: il primo numero che la coppia vede, ogni volta.", "The days-together counter: the first number a couple sees, every time.")}</figcaption></figure>
<figure class="rv"><img src="{d}img/noi/detail-thread.webp" alt="" loading="lazy"><figcaption>{T("Il filo: ogni gesto della coppia lo allunga. Un’idea semplice che dà ritmo all’app.", "The thread: every gesture makes it longer. A simple idea that gives the app its rhythm.")}</figcaption></figure>
</div></div></section>
<section class="paper"><div class="in">
<div class="sh"><span class="lbl">{T("Sistema visivo", "Visual system")}</span><div><h2>{T("Caldo, <em>elegante</em>, intimo.", "Warm, <em>elegant</em>, intimate.")}</h2><p class="mute">{T("Una palette di carta, cipria e bordeaux, e un serif classico accanto a un sans essenziale.", "A palette of paper, powder pink and burgundy, with a classic serif beside a clean sans.")}</p></div></div>
<div class="sw rv"><div style="background:#F5EDE6;color:#2A1A16;box-shadow:inset 0 0 0 1px #0000001a">Cream<br>#F5EDE6</div><div style="background:#B87D7A;color:#FFFDFB">{T("Rosa", "Rose")}<br>#B87D7A</div><div style="background:#6E2A2E;color:#F5EDE6">{T("Bordeaux", "Burgundy")}<br>#6E2A2E</div><div style="background:#C8A97E;color:#2A1A16">{T("Oro", "Gold")}<br>#C8A97E</div></div>
<div class="type rv"><div style="background:#F5EDE6;color:#2A1A16"><span class="lbl">Cormorant Garamond</span><span class="serif" style="font-size:clamp(48px,6.4vw,110px);line-height:.95">{T("Il vostro futuro.<br><i style='color:#6E2A2E'>La vostra storia.</i>", "Your future.<br><i style='color:#6E2A2E'>Your story.</i>")}</span></div>
<div style="background:#6E2A2E;color:#F5EDE6"><span class="lbl" style="color:#F5EDE6">Inter</span><span class="sans-inter" style="font-size:clamp(18px,1.6vw,24px);line-height:1.5">{T("Uno spazio privato per costruire il vostro domani, insieme. Solo voi due.", "A private space to build your tomorrow, together. Just the two of you.")}</span></div></div>
</div></section>
<section><div class="in two"><div><span class="lbl">{T("Il risultato", "The outcome")}</span><h2>{T("Un universo da vivere <em>in due</em>.", "A universe to live <em>together</em>.")}</h2></div>
<div class="txt rv"><p>{T("Un brand riconoscibile, un sito che racconta e raccoglie la lista d’attesa, e un’app web già usata dalle prime coppie. La versione per App Store e Google Play è in arrivo.", "A recognisable brand, a website that tells the story and collects the waitlist, and a web app already used by the first couples. The App Store and Google Play version is on the way.")}</p></div></div></section>
<section class="violet" style="padding:0"><div class="in"><a class="nextc" href="wrappiamo.html"><div><span class="lbl">{T("Prossimo progetto", "Next project")}</span><h2>Wrap<em>piamo</em></h2></div><span class="go"><b>↗</b></span></a></div></section>
""" + foot(d))

# ======================================================== HOME
CODE = ['const form = {', '  independent: true,', '  ideas: ["strategy",', '          "identity",', '          "digital"],', '  make: (vision) => {', '    design(vision);', '    return "what’s next";', '  }', '};', '// build something that matters', 'form.make(theFuture);']
import html as _h
code_lines = "".join(f'<span class="code-line"><b>{i+1:02d}</b><span class="code-content" data-code="{_h.escape(c, quote=True)}"></span></span>' for i, c in enumerate(CODE))
LAPTOP = f"""<div class="code-computer" role="img" aria-label="{T('Portatile FORM che si apre e mostra codice scritto in tempo reale','FORM laptop opening to show code being written live').replace('<span class=\"it\">','').replace('<span class=\"en\">',' / ').replace('</span>','')}">
<div class="computer-scene" aria-hidden="true"><div class="lap"><div class="lap-shadow"></div>
<div class="base"><div class="deck"><div class="speaker l"></div><div class="keys"></div><div class="speaker r"></div><div class="pad"></div><div class="notch"></div></div><div class="side front"></div><div class="side back"></div><div class="side left"></div><div class="side right"></div></div>
<div class="lid"><div class="lid-back"><span class="flogo">{LOGO}</span></div><div class="lid-edge front"></div><div class="lid-edge left"></div><div class="lid-edge right"></div>
<div class="lid-screen"><div class="bezel"><i class="cam"></i><div class="code-screen"><div class="code-toolbar"><span class="traffic"><i></i><i></i><i></i></span><span>form.studio / playground</span><span>live</span></div>
<div class="code-window"><div class="code-scroll">{code_lines}</div></div><div class="screen-status"><span><i></i>RUNNING</span><span>FORM STUDIO</span></div></div><div class="scr-shot scr-noi"><img src="img/noi/site.webp" alt=""></div><div class="scr-shot scr-wr"><img src="img/wr/home.webp" alt=""></div><i class="glare"></i></div></div></div>
</div></div><div class="computer-caption"><span>FORM® / creative systems</span><span>2026</span></div></div>"""
SERV = [("01", T("Strategia digitale", "Digital strategy"), T("Posizionamento, visione di prodotto, roadmap.", "Positioning, product vision, roadmap.")),
        ("02", T("Identità &amp; direzione creativa", "Identity &amp; creative direction"), T("Logo, sistemi visivi, tipografia, tono.", "Logo, visual systems, typography, tone.")),
        ("03", T("Web design &amp; sviluppo", "Web design &amp; development"), T("Siti distintivi, veloci, facili da aggiornare.", "Distinctive, fast, easy-to-update websites.")),
        ("04", T("Tecnologia creativa", "Creative technology"), T("Motion, 3D ed esperienze interattive.", "Motion, 3D and interactive experiences.")),
        ("05", T("Prodotti digitali", "Digital products"), T("App e piattaforme intorno alle persone.", "Apps and platforms built around people."))]
slist = "".join(f'<a class="rv" href="servizi.html#s{n}"><b>{n}</b><h3>{t}</h3><p>{d}</p><span class="go"><b>↗</b></span></a>' for n, t, d in SERV)
write("index.html", head("index.html", "FORM® — Studio creativo indipendente", "FORM® — Independent creative studio", "FORM è uno studio creativo indipendente: strategia, identità e digitale per brand e prodotti che non vogliono somigliare agli altri.") +
f"""<section class="hh"><div class="in">
<div class="g"><div>
<span class="lbl">{T("Strategia · identità · digitale", "Strategy · identity · digital")}</span>
<h1><span class="w"><span>{T("Idee che", "Ideas that")}</span></span><span class="w"><span><em>{T("cambiano", "change")}</em></span></span><span class="w"><span>{T("prospettiva", "perspective")}<span class="dot">.</span></span></span></h1>
<p class="lead">{T("Strategia, identità e digitale per brand e prodotti che non vogliono somigliare agli altri.", "Strategy, identity and digital for brands and products that refuse to look like everyone else.")}</p>
<div class="btns"><a class="btn" href="contatti.html">{T("Parliamo del progetto", "Talk about your project")} {ARROW}</a><a class="btn ghost" href="#lavori">{T("Guarda i lavori", "See the work")}</a></div>
</div>{LAPTOP}</div>
<div class="bar"><span>{T("Non seguiamo le forme. Le creiamo.", "We don’t follow forms. We create them.")}</span><span>{T("Scorri", "Scroll")} ↓</span></div>
</div></section>
{MQ}
<section class="portal-sec" aria-label="{T('Lo studio','The studio').replace('<span class="it">','').replace('<span class="en">',' / ').replace('</span>','')}"><div class="portal-sticky">
<div class="portal"><div class="portal-in"><p class="big">{T("Non facciamo semplicemente <em>siti.</em> Costruiamo ciò che viene <em>dopo.</em>", "We don’t just make <em>websites.</em> We build what comes <em>next.</em>")}</p></div><svg class="portal-ring" aria-hidden="true"><path d=""/></svg></div>
<p class="portal-hint">{T("Scorri per entrare", "Scroll to enter")} ↓</p>
</div></section>
<section class="paper statement" style="padding-top:clamp(20px,3vw,40px)"><div class="in">
<div class="g"><div><span class="lbl">{T("Lo studio", "The studio")}</span></div>
<div class="rv"><p>{T("FORM unisce visione strategica, sensibilità estetica e competenza tecnologica. Diamo forma a brand, piattaforme ed esperienze digitali pensate per lasciare il segno.", "FORM brings together strategic vision, aesthetic sensitivity and technical skill. We shape brands, platforms and digital experiences designed to leave a mark.")}</p><p style="margin-top:24px"><a class="under" href="studio.html">{T("Scopri lo studio", "Meet the studio")} ↗</a></p></div></div>
</div></section>
<section id="lavori"><div class="in">
<div class="sh"><span class="lbl">{T("Progetti", "Work")}</span><div><h2>{T("Ogni progetto ha una <em>forma</em> da scoprire.", "Every project has a <em>shape</em> to discover.")}</h2></div></div>
<div class="cards"><a class="card c1" href="case-study/wrappiamo.html"><div class="txt"><span class="lbl">{T("Sito web · Wrapping e PPF", "Website · Wrapping &amp; PPF")}</span><h3>Wrap<em>piamo</em></h3><p>{T("Il sito di uno studio di wrapping e PPF: auto, barche e interni raccontati come lavori di sartoria, con un preventivo in un minuto.", "The website of a wrapping and PPF studio: cars, boats and interiors presented as tailored work, with a one-minute quote.")}</p><dl><dt>{T("Ambito", "Scope")}</dt><dd>{T("Web design · Sviluppo · SEO", "Web design · Development · SEO")}</dd></dl><span class="go">Case study <b>↗</b></span></div><div class="art wr"><div class="t"><span>WR / 001</span><span>Web</span></div>{wrart()}<div class="b"><span>{T("Cambia colore. Proteggi tutto.", "Change colour. Protect everything.")}</span><span>2026</span></div></div></a>
<a class="card c2" href="case-study/noi.html"><div class="txt"><span class="lbl">{T("Brand experience · App", "Brand experience · App")}</span><h3>Noi<em>.</em></h3><p>{T("L’app privata per le coppie: sogni, ricordi, lettere da aprire un giorno. Brand, sito e prodotto.", "The private app for couples: dreams, memories, letters to open one day. Brand, website and product.")}</p><dl><dt>{T("Stato", "Status")}</dt><dd>{T("Web app attiva · store in arrivo", "Web app live · stores coming")}</dd></dl><span class="go">Case study <b>↗</b></span></div><div class="art nreal"><div class="t"><span>NOI / 002</span><span>App</span></div>{noiart()}<div class="b"><span>{T("Un universo per due", "A universe for two")}</span><span>2026</span></div></div></a>
<a class="card c3" href="progetti.html"><div class="txt"><span class="lbl">Creative technology</span><h3>{T("Esperimenti di <em>forma</em>", "Experiments in <em>form</em>")}</h3><p>{T("Il nostro laboratorio di 3D, motion e interazione. Il portatile qui sopra è nato qui.", "Our lab for 3D, motion and interaction. The laptop above was born here.")}</p><dl><dt>{T("Tipo", "Type")}</dt><dd>{T("Ricerca interna", "Internal research")}</dd></dl><span class="go">{T("Tutti i progetti", "All work")} <b>↗</b></span></div><div class="art lab"><div class="t"><span>LAB / 003</span><span>3D · Motion</span></div><div class="gridl"></div><div class="cube"><span>F</span></div><div class="b"><span>Digital matter</span><span>{T("In corso", "Ongoing")}</span></div></div></a></div><div class="cdots" aria-hidden="true"><i></i><i></i><i></i></div>

</div></section>
<section class="man"><div class="in"><div class="ring" aria-hidden="true"></div>
<p class="rv">{T("Meno rumore.<em>Più significato.</em>Meno convenzioni.<em>Più possibilità.</em>", "Less noise.<em>More meaning.</em>Fewer conventions.<em>More possibilities.</em>")}</p>
</div></section>
<section class="paper"><div class="in">
<div class="sh"><span class="lbl">{T("Competenze", "Capabilities")}</span><div><h2>{T("Pensiamo. <em>Progettiamo.</em> Realizziamo.", "We think. <em>We design.</em> We build.")}</h2></div></div>
<div class="slist">{slist}</div>
</div></section>
<section><div class="in">{offers_block()}<p style="margin-top:34px"><a class="under" href="servizi.html#offerte">{T("Tutti i servizi e i dettagli", "All services and details")} ↗</a></p></div></section>
<section style="padding-top:0"><div class="in">
<div class="sh"><span class="lbl">{T("Metodo", "Method")}</span><div><h2>{T("Quattro fasi.<br>Sempre <em>chiare</em>.", "Four phases.<br>Always <em>clear</em>.")}</h2></div></div>
<div class="phases">
<div class="phase rv"><span class="n">01 · {T("Ascolto", "Listen")}</span><h3>{T("Capire", "Understand")}</h3><p>{T("Contesto, persone, obiettivi. Le domande scomode all’inizio.", "Context, people, goals. The hard questions first.")}</p></div>
<div class="phase rv"><span class="n">02 · {T("Direzione", "Direction")}</span><h3>{T("Decidere", "Decide")}</h3><p>{T("Posizionamento, concept e tono, prima della forma.", "Positioning, concept and tone, before the form.")}</p></div>
<div class="phase rv"><span class="n">03 · {T("Forma", "Form")}</span><h3>{T("Progettare", "Design")}</h3><p>{T("Identità, interfacce e prototipi, iterati insieme.", "Identity, interfaces and prototypes, iterated together.")}</p></div>
<div class="phase rv"><span class="n">04 · {T("Lancio", "Launch")}</span><h3>{T("Costruire", "Build")}</h3><p>{T("Sviluppo, test, messa online. Poi misuriamo e miglioriamo.", "Build, test, launch. Then we measure and improve.")}</p></div>
</div></div></section>
""" + cta() + foot())

# ======================================================== 404
write("404.html", head("404.html", "Pagina non trovata — FORM®", "Page not found — FORM®", "Pagina non trovata.", "/", intro=False) +
f"""<section class="e404"><div class="play" aria-hidden="true"><i class="ball"></i></div><div><div class="num">4<span class="slot"></span>4</div><p class="hint lbl">{T("Lancia la O", "Throw the O")}</p>
<h1>{T("Questa forma non esiste.<br><em>Ancora.</em>", "This form doesn’t exist.<br><em>Yet.</em>")}</h1>
<p>{T("La pagina che cerchi è stata spostata o non c’è mai stata. Ripartiamo da qualcosa che esiste.", "The page you’re looking for has moved or never existed. Let’s start again from something real.")}</p>
<div class="btns"><a class="btn" href="/index.html">Home {ARROW}</a><a class="btn ghost" href="/contatti.html">{T("Contatti", "Contact")}</a></div></div></section>
""" + foot("/"))

(OUT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#111014"/><g transform="rotate(35 32 32)"><rect x="19" y="12" width="26" height="40" rx="13" fill="none" stroke="#9b76ea" stroke-width="8"/></g></svg>', encoding="utf-8")
print("ok")
