"""Standalone invitation and partner pages for the symposium."""
from navigation import navigation, event_name
from pathlib import Path
from html import escape
import json
from datetime import datetime
from media import INTERCHEESE_URL, SOURCES
from contributors import speaker_directory
from gathering import BAE_LINKS, reading

EUROSPES = "https://eurospes.org/"
MSR = "https://msr.aom.org"
BOOK_TITLE = "Omarm je niet-weten: zakendoen met het onbekende"
CHAIR = {
    "nl": [
        "Beste collega’s, studenten en belangstellenden,",
        "Misschien kent u het moment waarop iedereen aan tafel naar u kijkt. Er ligt een advies, de cijfers zijn doorgerekend, maar u aarzelt. Iemand zal de gevolgen van dit besluit dragen. Heeft die persoon al kunnen spreken? Juist in dat ogenblik, voordat een besluit vastligt, begint voor mij de vraag naar menselijk onderscheidingsvermogen.",
        "In de wereld van het management is ‘ik weet het nog niet’ een moeilijke zin. Er wordt van ons verwacht dat we richting geven. Toch kan juist die zin een gesprek openen dat anders gesloten blijft. Een ondernemer die over opvolging begint, kan voor het eerst horen wat haar opvolger zelf wil. Een zorgprofessional die even wacht met een oplossing, geeft een buurtbewoner de gelegenheid te vertellen wat er werkelijk op het spel staat.",
        "AI maakt deze vraag dringender. Een systeem kan in enkele seconden een overtuigend antwoord geven. Wij moeten nog steeds kunnen uitleggen waarom we dat antwoord volgen en tegenover wie we daarvoor instaan. Vanuit de leerstoel Business & Spiritualiteit wil ik met u onderzoeken hoe we die verantwoordelijkheid oefenen, ook als onze overtuigingen uiteenlopen.",
        "Op zaterdag 20 maart 2027 nodig ik u uit in het Koetshuis van Nyenrode. Breng één besluit mee waarover u nog twijfelt. Misschien vindt u in een workshop, in de verhalen uit de buurt of in een gesprek na de keynote woorden voor een vraag die op uw werk nog geen plaats heeft gekregen. Ik hoop u in Breukelen te ontmoeten.",
        "Met hartelijke groet,",
    ],
    "en": [
        "Dear colleagues, students and friends,",
        "Perhaps you know the moment when everyone at the table turns to you. The recommendation is in, the figures have been checked, and still you hesitate. Someone will have to live with this decision. Have they had a chance to speak? For me, the question of human discernment begins in that pause, while the decision is still ours to make.",
        "In management, ‘I don’t know yet’ can be a difficult thing to say. People expect us to offer direction. Yet those few words can open a conversation that would otherwise stay closed. A business owner who raises the question of succession may hear, for the first time, what her successor wants. A care professional who holds back a proposed solution gives a neighbour time to say what is really at stake.",
        "AI lends urgency to this question. A system can offer a persuasive answer in seconds. We still have to explain why we followed it, and to whom we are answerable. Through the Chair of Business & Spirituality, I want to explore how we practise that responsibility together, including when our convictions differ.",
        "I invite you to the Koetshuis (Coach House) at Nyenrode on Saturday 20 March 2027. Bring one decision about which you still have doubts. A workshop, a story from a neighbourhood or a conversation after the keynote may help you find words for a question that has yet to find a place at work. I hope to meet you in Breukelen.",
        "With warm regards,",
    ]
}

PARTNER_LOGOS = {
    "logo.svg": "nyenrode",
    "bae.svg": "bae",
    "msr.png": "msr",
    "intercheese-holland.png": "intercheese",
    "european-spes.png": "spes",
}


def partner_logo(asset, name):
    return f'<img class="partner-logo partner-logo--{PARTNER_LOGOS[asset]}" src="assets/{asset}" alt="{name}" loading="lazy">'


def pages(out, lang, form_url=''):
    def t(nl, en): return nl if lang == "nl" else en
    home = t("index.html","en.html")
    registration_href = f"{home}#registration"
    def write(slug, heading, sub, body):
        header, footer = navigation(lang, slug)
        html = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{heading} · {event_name(lang)}</title><link rel="stylesheet" href="style.css"><script src="site.js" defer></script></head><body>{header}<main id="main" class="subpage"><section class="mast"><div class="wrap"><div class="eyebrow"><span></span>{sub}</div><h1>{heading}</h1></div></section><div class="wrap prose">{body}<p class="aside-links"><a class="textlink" href="{home}#programme">{t("Naar het programma","Explore the programme")}</a><a class="textlink" href="{home}">Symposium</a></p></div></main>{footer}</body></html>'''
        if slug == "invitation":
            welcome = t("Van harte welkom op Nyenrode", "A warm welcome to Nyenrode")
            role = t("Voorzitter van het symposium", "Gathering chair")
            date = t("Zaterdag 20 maart 2027", "Saturday 20 March 2027")
            attend = t("Aanmelden voor het symposium", "Register for the symposium")
            register = f'<a class="btn navy" data-register href="{registration_href}">{attend}</a>'
            scenery = t("Kasteel Nyenrode en de brug over de gracht, Breukelen.", "Nyenrode Castle and the bridge across the moat, Breukelen.")
            lead = t("Ik nodig u graag uit om samen te onderzoeken hoe we besluiten nemen wanneer de uitkomst onzeker is.", "I invite you to join me in exploring how we make decisions when the outcome is uncertain.")
            main = f'''<main id="main" class="invitation-page">
            <section class="welcome-band"><div class="wrap welcome-grid"><div class="welcome-copy"><div class="eyebrow"><span></span>{heading}</div><h1>{welcome}</h1><p class="welcome-lead">{lead}</p><p class="welcome-date">{date} · 10.00–15.00 · Breukelen</p>{register}</div>
            <figure class="welcome-portrait"><img src="assets/sharda.webp" fetchpriority="high" alt="Prof. dr. Sharda Nandram"><figcaption><strong>Prof. dr. Sharda Nandram</strong><span>{role}</span></figcaption></figure></div></section>
            <article class="wrap welcome-letter">{body}{reading(t)}</article><section class="wrap welcome-estate"><figure><img src="assets/bridge.webp" loading="lazy" alt="{scenery}"><figcaption>{scenery}</figcaption></figure>
            <div class="welcome-actions">{register}<a class="textlink" download href="flyers/symposium-{lang}.pdf">{t("Download symposiumflyer","Download symposium flyer")} (PDF)</a><a class="textlink" href="{home}#programme">{t("Bekijk het programma","Explore the programme")}</a></div></section></main>'''
            assets = '<script src="registration-config.js" defer></script><script src="site.js" defer></script>'
            html = f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{heading} · {event_name(lang)}</title><link rel="stylesheet" href="style.css">{assets}</head><body>{header}{main}{footer}</body></html>'
        (out / f"{slug}-{lang}.html").write_text(html,encoding="utf-8")
    updates = json.loads(Path(__file__).with_name("event-updates.json").read_text("utf-8"))
    blog = t("Liveblog", "Live Blog")
    outcomes = t("Opbrengsten & vervolg", "Outcomes & follow-up")
    event_date = t("20 maart 2027 · Nyenrode", "20 March 2027 · Nyenrode")
    for slug, heading, empty, cross_slug, cross_title in [
        ("live-blog", blog,
         t("Volg hier op 20 maart de gesprekken in Breukelen. Zodra het symposium begint, vind je hier korte verslagen van de panels en workshops.",
           "Follow the conversations in Breukelen on 20 March. During the symposium, short updates from the panels and workshops will appear here."),
         "outcomes", outcomes),
        ("outcomes", outcomes,
         t("Na het symposium delen we hier wat deelnemers uit de workshops meenemen, welke vragen openblijven en welke vervolgstappen worden afgesproken.",
           "After the symposium, this page will bring together workshop insights, open questions and any next steps agreed by participants."),
         "live-blog", blog),
    ]:
        articles = []
        for entry in sorted(updates[slug], key=lambda item: datetime.fromisoformat(item["date"]), reverse=True):
            date = datetime.fromisoformat(entry["date"])
            label = date.strftime("%d-%m-%Y" if lang == "nl" else "%d %b %Y")
            if "T" in entry["date"]:
                label += date.strftime(" · %H:%M")
            copy = entry[lang]
            resource = ""
            if "link" in copy:
                resource = f'<p><a href="{escape(copy["link"], quote=True)}">{escape(copy["link_label"])}</a></p>'
            articles.append(f'<article class="event-entry"><time datetime="{escape(entry["date"],quote=True)}">{label}</time><h2>{escape(copy["title"])}</h2><p>{escape(copy["body"])}</p>{resource}</article>')
        content = "".join(articles) or f'<p class="event-intro">{empty}</p>'
        content += f'<p><a class="textlink" href="{cross_slug}-{lang}.html">{cross_title}</a></p>'
        write(slug, heading, event_date, content)
    book_copy = t(
        """<p>Wat doe je wanneer de cijfers kloppen en je toch voelt dat er iets niet klopt? Wanneer je moet beslissen voordat je het weet?</p>
        <p>In <em>Omarm je niet-weten</em> vertellen dertien ondernemers, bestuurders, adviseurs en opleiders over het moment waarop hun weten ophield, in hun werk of thuis, en over wat er daarna gebeurde. Zij volgden bij prof. dr. Sharda Nandram de leergang Business en Spiritualiteit aan Nyenrode Business Universiteit. Sharda Nandram geeft er de taal en de instrumenten bij: van wat je weet tot wat je nooit zult weten.</p>
        <p>Een boek voor wie leidinggeeft, onderneemt of adviseert en het niet-weten niet langer wil wegwerken. Je leert het zien als een bron: van verwondering, van echte ontmoeting en van iets nieuws dat nog geen naam heeft. Met oefeningen om er zelf mee aan de slag te gaan.</p>
        <p><strong>Dit boek verschijnt op 20 maart 2027</strong>, tijdens het symposium <em>Zakendoen met het onbekende</em> op Nyenrode.</p>""",
        """<p>What do you do when the numbers add up and you still feel something is wrong? When you have to decide before you know?</p>
        <p>In <em>Omarm je niet-weten</em>, thirteen entrepreneurs, executives, advisers and educators describe the moment they reached the limits of what they knew, at work or at home, and what happened next. They studied with Professor Sharda Nandram on the Business and Spirituality programme at Nyenrode Business University. Sharda Nandram offers language and tools for exploring the range from what you know to what you will never know.</p>
        <p>This book is for people who lead, run a business or advise others and want to stop trying to explain uncertainty away. It offers exercises to help you discover what can come from not knowing: a sense of wonder, a genuine encounter or something new that has yet to find a name.</p>
        <p><strong>The book will be published on 20 March 2027</strong> at the <em>Zakendoen met het onbekende</em> symposium at Nyenrode.</p>"""
    )
    write("boek", BOOK_TITLE, t("Boekpresentatie", "Book presentation"), book_copy)
    letter = ''.join(f'<p>{p}</p>' for p in CHAIR[lang])
    signature = t('Voorzitter BenS · Hoogleraar Business & Spiritualiteit','Gathering Chair · Full Professor of Business & Spirituality')
    write("invitation",t("Een uitnodiging van de voorzitter","An invitation from the chair"),"Prof. dr. Sharda Nandram",letter+f'<div class="signature"><b>Prof. dr. Sharda Nandram</b><p>{signature}<br>Nyenrode Business Universiteit</p></div>')
    write("speakers", t("Sprekers","Speakers"), event_name(lang), speaker_directory(lang, home))
    people = [
      ("Nyenrode Business Universiteit","https://www.nyenrode.nl/","logo.svg",t("De Leerstoel Business & Spiritualiteit neemt het initiatief voor het symposium. Nyenrode ontvangt de deelnemers op het landgoed in Breukelen.","The Chair of Business & Spirituality convenes the symposium. Nyenrode welcomes participants to the estate in Breukelen.")),
      ("De Buurt als Ecosysteem (BAE)","https://debuurtalsecosysteem.nl/","bae.svg",t("BAE brengt de ervaringen van buurtbewoners en mensen uit de zorgpraktijk in het plenaire panel en de parallelle workshop.","BAE brings the experience of neighbourhood residents and care practitioners into the plenary panel and the parallel workshop.")),
      ("MSR / AOM",MSR,"msr.png",t("De Management, Spirituality, and Religion Division van de Academy of Management verbindt onderzoekers en docenten die spiritualiteit in het werk en in organisaties bestuderen.","The Management, Spirituality, and Religion Division of the Academy of Management connects researchers and educators studying spirituality at work and in organisations.")),
      ("European SPES Institute (EuroSPES)",EUROSPES,"european-spes.png",t("Het European SPES Institute brengt onderzoekers en mensen uit de praktijk met elkaar in gesprek over de rol van spiritualiteit en ethiek in het economisch leven.", "The European SPES Institute brings researchers and practitioners together to explore how spirituality and ethics shape economic life and business decisions.")),
      ("Intercheese Holland",INTERCHEESE_URL,"intercheese-holland.png",t("Intercheese Holland is een familiebedrijf uit Veenendaal dat sinds 1959 in kaas handelt. Het bedrijf steunt dit symposium.","Intercheese Holland is a family business in Veenendaal that has traded in cheese since 1959. The company supports this symposium."))
    ]
    partner_nav = f'<nav class="aside-links" aria-label="{t("Organisatie","Organisation")}"><a href="{home}#organising-team">{t("Organisatieteam","Organising team")}</a><a href="{home}#organisation-showcase">{t("Organisaties in de praktijk","Organisation showcase")}</a></nav>'
    partner_cards = []
    for name,url,logo,desc in sorted(people, key=lambda entry: entry[0].casefold()):
        brand = f'<a class="partner-brand" href="{url}">{partner_logo(logo, name)}</a>' if logo else ""
        link = f'<a class="textlink" href="{url}">{t("Bezoek de website","Visit the website")}</a>' if url else ''
        if logo == "bae.svg":
            link = BAE_LINKS
        partner_cards.append(f'<article class="partner-card"><h2>{name}</h2>{brand}<p>{desc}</p>{link}</article>')
    write("partners",t("Organisatie & partners","Organisers & partners") ,event_name(lang),partner_nav + '<div class="partner-directory">' + "".join(partner_cards) + '</div>')
    captions = [t("Kasteel Nyenrode","Nyenrode Castle"),t("De brug op het landgoed","The estate bridge"),t("Damherten","Fallow deer"),t("Pauw","Peacock"),t("Nandoe","Rhea"),t("Wilde eend op landgoed Nijenrode","Mallard on the Nijenrode estate"),"Prof. dr. Sharda Nandram","Jos de Blok"]
    credit_cards=[]
    for label, key in zip(captions, ["castle.webp","bridge.webp","estate-deer.jpg","estate-peacock.webp","estate-rhea.jpg","estate-duck.webp","sharda.webp","jos-de-blok.jpg"]):
        _,source,credit=SOURCES[key]
        credit_cards.append(f'<article class="partner-card"><h2>{label}</h2><p>{credit}</p><a href="{source}">{t("Fotobron","Image source")}</a></article>')
    credit_cards.append(f'<article class="partner-card"><h2>Monique Runge</h2><p>TwinMore · <cite>Mens zijn in het tijdperk van AI</cite></p></article>')
    credit_cards.append(f'<article class="partner-card"><h2>Henk van Beek</h2><p>{t("Met AI bewerkte versie van het aangeleverde portret.", "AI-edited version of the supplied portrait.")}</p></article>')
    credit_cards.append(f'<article class="partner-card"><h2>Geert Quint</h2><p>{t("Met AI bewerkte versie van het aangeleverde portret.", "AI-edited version of the supplied portrait.")}</p></article>')
    credit_cards.append(f'<article class="partner-card"><h2>{t("Workshopbeelden","Workshop images")}</h2><p>{t("De vijf workshopkaarten tonen met AI gemaakte illustratieve scènes.", "The five workshop cards feature AI-generated illustrative scenes.")}</p></article>')
    write("credits",t("Fotografie","Photography") ,event_name(lang),"".join(credit_cards))
