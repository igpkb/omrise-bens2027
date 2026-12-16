from navigation import navigation
"""Build the Dutch and English conference pages from the confirmed programme."""
from editorial import BOOK_TITLE, EUROSPES, MSR, pages, event_name, partner_logo
from contributors import NAMES, org_logo, speaker_directory
from gathering import WORKSHOP_CODES, launch_title, launch_description, workshop_badge
from media import INTERCHEESE_URL, SOURCES
from research import research_showcase
from gathering import ATLAS_LINK, BAE_LINKS, BAE_PROJECT_URL, BAE_URL, organising_team, reading, showcase, takeaways, workshop_question
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist"
PROFILE = "https://www.nyenrode.nl/faculteit-en-onderzoek/personen/p/sharda-nandram"
CAMPUS = "https://www.nyenrode.nl/over-ons/over-Nyenrode/locaties/breukelen"
FORM_CONFIG = ROOT / "form-url.txt"
registration_config = (OUT / "registration-config.js").read_text(encoding="utf-8")
match = re.search(r"""window\.BENS_REGISTRATION_URL\s*=\s*['"]([^'"]+)['"]""", registration_config)
FORM = match.group(1) if match else (FORM_CONFIG.read_text().strip() if FORM_CONFIG.exists() else "")

def icon(name):
    paths = {
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
        "pin": '<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.5"/>',
        "book": '<path d="M2 5c4-1 7-1 10 2 3-3 6-3 10-2v14c-4-1-7-1-10 1-3-2-6-2-10-1ZM12 7v13"/>',
        "people": '<circle cx="9" cy="8" r="3"/><path d="M2 20c0-4 3-7 7-7s7 3 7 7m-1-15a3 3 0 0 1 0 6m3 3c3 1 4 3 4 6"/>',
        "leaf": '<path d="M4 18C0 6 11 3 21 3c-1 12-7 18-15 15m-3 3L15 9"/>',
        "wind": '<path d="M2 9h12a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M4 17h4"/>',
        "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4m6-4v4M9 18v4m6-4v4M2 9h4m-4 6h4m12-6h4m-4 6h4"/>',
        "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
        "prev": '<path d="m14 5-7 7 7 7"/>',
        "next": '<path d="m10 5 7 7-7 7"/>',
        "download": '<path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/>',
    }
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'

def build(lang):
    def t(nl, en): return nl if lang == "nl" else en
    other = t("en.html", "index.html")
    title = t("Zakendoen met het onbekende", "Doing business with the unknown")
    date = t("Zaterdag 20 maart 2027", "Saturday 20 March 2027")
    subject = event_name(lang)
    reg = t("Aanmelden", "Register")
    prog = t("Programma", "Programme")
    invitation = t("Uitnodiging", "Invitation")
    research = t("Onderzoek", "Research")
    visit = t("Locatie", "Venue")
    header, footer = navigation(lang)
    def tag(label): return f'<div class="eyebrow"><span></span>{label}</div>'
    def detail(head, body): return f'<details><summary>{head}<i aria-hidden="true"></i></summary><div class="answer">{body}</div></details>'
    workshops = [
      ("leaf",t("Sterfelijkheidsbewustzijn","Mortality awareness"),t("Eindigheid, opvolging en nalatenschap","Finitude, succession and legacy"),t("Opvolging is de achilleshiel van veel familiebedrijven. Ligt dat aan de regeling, of aan wat eraan voorafgaat: de moeite om los te laten? Wat gebeurt er met een leider die de eigen eindigheid onder ogen ziet? Maakt dat besef behoudend, of opent het de weg naar overdracht en nalatenschap? In deze workshop onderzoek je die vragen aan de hand van je eigen keuzes, in je bedrijf en daarbuiten.","Succession is the Achilles’ heel of many family businesses. Is the difficulty in the arrangements, or does it begin earlier, with the struggle to let go? What happens when leaders face their own mortality? Does it make them hold on to what they have, or open the way to handing over responsibility and leaving a legacy? In this workshop you explore these questions through your own choices, in your business and beyond.")),
      ("wind",t("Geavanceerde ademtechnieken","Advanced breathing techniques"),t("Aandacht onder druk","Attention under pressure"),t("Wat merk je aan je adem wanneer een gesprek spannend wordt? Verken adem, aandacht en de ruimte om bewust te reageren in je werk. Sharda verkent voor deze sessie ook Sooksma vyayama in een meditatieve vorm, met muziek uit verschillende culturen.","What do you notice about your breathing when a conversation gets difficult? Explore breathing, attention and the space to choose how you respond at work. Sharda is also exploring a meditative form of Sooksma vyayama with music from different cultures for this session.")),
      ("people","De Buurt als Ecosysteem",t("<em>Leren van voorbeelden</em> – Zorg in de buurt, wereldwijd","<em>Learning from examples</em> – Neighbourhood care around the world"),t("Hoe regelen andere landen zorg in en met de buurt? Met de atlas van de Lerende Buurt verken je voorbeelden uit de hele wereld, van Kerala tot Denemarken, en onderzoek je wat ervan past in jouw buurt of organisatie.","How do other countries organise care in and with neighbourhoods? Using the Lerende Buurt atlas, you explore examples from around the world, from Kerala to Denmark, and consider what might work in your own neighbourhood or organisation.")+" "+BAE_LINKS),
      ("chip",t("Technologie & AI","Technology & AI"),t("Wat blijft mensenwerk?","What calls for human judgement?"),t("Een algoritme doet een aanbeveling die ingrijpt in iemands leven. Wie kan die aanbeveling bevragen? Bespreek waar ruimte nodig is voor ervaring, twijfel en verantwoordelijkheid.","An algorithm makes a recommendation that affects someone’s life. Who gets to question it? Discuss where a decision needs room for experience, doubt and accountability.")),
      ("shepherd",t("AI weet het. En jij?","AI knows. Do you?"),t("Mens zijn in het tijdperk van AI","Being human in the age of AI"),t("Wat betekent het om zelf te kiezen wanneer AI sneller een antwoord geeft? Je scoort je organisatie op zes menselijke condities, van gedeeld doel tot leiderschap. Bij je laagste score hoort een trage vraag. In tweetallen luister je naar elkaars antwoord, met een scène uit De Alchemist van Paulo Coelho als spiegel. Je gaat naar huis met één zin die je maandag wilt uitspreken en één stap voor de week erna.","What does it mean to choose for yourself when AI has a faster answer? Score your organisation on six human conditions, from shared purpose to leadership. Your lowest score leads to a question worth sitting with. In pairs, listen to each other and reflect on a scene from Paulo Coelho’s The Alchemist. Leave with one sentence you want to say on Monday and one step to take that week."))
    ]
    plenaries = [
      (t("Opening · 10 min","Opening · 10 min"),"Being Human in the Age of AI",t("Sharda Nandram opent het symposium. Menselijk onderscheidingsvermogen verbindt innerlijk leven met de gevolgen van ons handelen. Wat besteden we uit aan AI, en wie draagt de verantwoordelijkheid?","Sharda Nandram opens the symposium. Discernment connects inner life with the consequences of our actions. What can we entrust to AI, and who remains answerable?")),
      (t("Panelgesprek · 50 min","Panel discussion · 50 min"),"De Buurt als Ecosysteem",t("<em>Transitie als zakendoen met het onbekende</em><br>Een transitie is geen project met een begin, een eind en een uitkomst die vooraf vaststaat. Zij speelt op meerdere niveaus tegelijk: bij mensen die een nieuwe rol krijgen, bij organisaties die hun routines verleggen, in het stelsel en in de waarden waarop wij sturen. Niemand overziet het geheel. Aan de hand van De Buurt als Ecosysteem laat Sharda Nandram zien wat het vraagt om te handelen terwijl je de uitkomst nog niet kent. Sharda Nandram leidt het gesprek met Jos de Blok.","<em>Transition as doing business with the unknown</em><br>A transition is not a project with a fixed beginning, end and outcome. It unfolds on several levels at once: in the lives of people taking on new roles, in organisations changing their routines, in the wider system and in the values that guide decisions. No one sees the whole picture. Through De Buurt als Ecosysteem, Sharda Nandram explores what it takes to act before you know the outcome. Sharda Nandram moderates the discussion with Jos de Blok.")),
      (t("Panelsessie · 40 min","Panel session · 40 min"),t("Menselijk onderscheidingsvermogen in een tijd van AI","Human discernment in an age of AI"),t("Puneet Bindlish bespreekt deze vraag; Geert Quint is gevraagd als gesprekspartner. Wanneer neem je een AI-advies over en wanneer vertrouw je op je eigen oordeel? Het panel bespreekt wie een advies kan bevragen en wie verantwoordelijkheid draagt voor het besluit.","Puneet Bindlish explores this question. Geert Quint has been approached to join the conversation. When do you follow an AI recommendation, and when do you trust your own judgement? The panel considers who can question a recommendation and who takes responsibility for the decision.")),
      (t("Lancering · exclusieve preview · 10 min","Launch · exclusive preview · 10 min"),launch_title(t),launch_description(t)),
      (t("Boekpresentatie · 10 min","Book presentation · 10 min"),f'<a href="boek-{lang}.html">{BOOK_TITLE}</a>',t("Het boek vormt het vertrekpunt voor een gesprek over handelen wanneer de uitkomst onzeker is.","The book opens a conversation about acting when the outcome is uncertain.")),
    ]
    questions = [
      (t("Mensbeeld & waardigheid","Personhood & dignity"),t("Ontologie. Welke ruimte heeft iemand op het werk nodig om een eigen oordeel te vormen? Wat blijft buiten het bereik van een model dat mensen beschrijft of voorspelt?","Ontology. What space does someone need at work to form their own judgement? What remains beyond a model that describes or predicts human behaviour?")),
      (t("Kennis & ervaring","Knowledge & experience"),t("Epistemologie. Hoe wegen we intuïtie, geweten en ervaringskennis naast een algoritmisch advies? Hoe onderzoeken we die verschillende bronnen van kennis zorgvuldig?","Epistemology. How do we weigh intuition, conscience and lived experience alongside algorithmic advice? How can we study these sources of knowledge with care?")),
      (t("Waarden & macht","Values & power"),t("Axiologie. Wiens waarden gaan schuil achter een besluit om werk te automatiseren? Welke stemmen ontbreken wanneer opvattingen over het goede leven botsen?","Axiology. Whose values shape a decision to automate work? Whose voice is missing when different ideas of a good life come into conflict?")),
      (t("Handelen & organiseren","Action & organising"),t("Praxeologie. Wanneer maakt AI ruimte voor aandacht in de zorg of op het werk? Wie kan ingrijpen als een systeem die ruimte juist verkleint?","Praxeology. When does AI make room for attention in care or at work? Who can intervene when a system begins to narrow that space?")),
      (t("Onderwijs & praktijk","Teaching & practice"),t("Hoe leren studenten en managers herkennen wanneer zij op AI kunnen vertrouwen en wanneer ze zelf vragen moeten blijven stellen?","How can students and managers learn when to rely on AI and when to keep asking questions themselves?"))
    ]
    def profile(key, label=None):
        return f'<a href="speakers-{lang}.html#{key}">{label or NAMES[key]}</a>'
    credits = {
        "shepherd": ("shepherd", t("Een herder en een kudde bij een splitsing in het pad.", "A shepherd and flock at a fork in the path."), '<div class="credit-row">' + profile("monique-runge") + org_logo("monique-runge") + '</div>'),
        "leaf": ("mortality", t("Twee generaties bekijken een familiealbum.", "Two generations look through a family album."), profile("henk-van-beek")),
        "wind": ("breathing", t("Een vrouw neemt buiten even de tijd voor haar ademhaling.", "A woman pauses to focus on her breathing outdoors."), profile("sharda-nandram")),
        "people": ("bae", t("Buurtbewoners en een zorgverlener in gesprek aan tafel.", "Neighbours and a care professional talk around a table."), ATLAS_LINK),
        "chip": ("technology", t("Twee mensen bespreken een netwerk op een laptopscherm.", "Two people discuss a network displayed on a laptop."), profile("puneet-bindlish") + t(" en ", " and ") + profile("geert-quint")),
    }
    cards = []
    choices = []
    programme_workshops = []
    workshop_titles = {}
    flyer_items = [f'<li><a download href="flyers/symposium-{lang}.pdf">{t("Symposiumflyer","Symposium flyer")} (PDF)</a></li>']
    for symbol,title_text,subtitle,description in workshops:
        slug,alt,credit = credits[symbol]
        badge = workshop_badge(slug)
        number, _ = WORKSHOP_CODES[slug]
        workshop_titles[slug] = f"Workshop {number} · {title_text}"
        programme_workshops.append(f'<li><a href="#workshop-{slug}">{badge} {title_text}</a></li>')
        choices.append(f'<li><a href="#workshop-{slug}">{badge}<strong>{title_text}</strong><span>{workshop_question(slug, t)}</span></a></li>')
        flyer_url = f"flyers/{slug}-{lang}.pdf"
        flyer_items.append(f'<li><a download href="{flyer_url}">{badge} {title_text} (PDF)</a></li>')
        cards.append(f'''<article class="workshop workshop-card" id="workshop-{slug}">
            <img class="workshop-image" src="assets/workshop-{slug}.webp" width="764" height="508" alt="{alt}" loading="lazy">
            <div class="workshop-copy">{badge}<h3>{title_text}</h3><p class="sub">{subtitle}</p><p>{description}</p>
            <div class="workshop-credit"><span>{t("Workshopbegeleiding","Workshop contributors")}</span>{credit}</div>
            <a class="textlink flyer-download" download href="{flyer_url}">{t("Download workshopflyer","Download workshop flyer")} (PDF)</a></div></article>''')
    workshop_cards = ''.join(cards)
    notes = json.loads((ROOT / "workshop-notes.json").read_text(encoding="utf-8"))
    notes_section = takeaways(OUT, lang, t, workshop_titles, notes)
    embedded_form = ""
    if FORM:
        embed_url = FORM + ("&" if "?" in FORM else "?") + "embedded=true&hl=" + lang
        frame_title = t("Deelnameformulier Business en Spiritualiteit", "Business and Spirituality participation form")
        embedded_form = f'<div class="wrap form-frame"><iframe src="{escape(embed_url,quote=True)}" title="{frame_title}" loading="lazy" width="100%" height="1950"></iframe></div>'
    session_entries = []
    for number, (kind, name, desc) in enumerate(plenaries, start=1):
        anchor = ''
        if name == "De Buurt als Ecosysteem":
            anchor = ' id="bae-panel"'
            desc = desc.replace("Jos de Blok", profile("jos-de-blok"))
            desc += " " + BAE_LINKS
            desc = desc.replace("Sharda Nandram", profile("sharda-nandram","Sharda Nandram"))
        if name == t('Menselijk onderscheidingsvermogen in een tijd van AI', 'Human discernment in an age of AI'):
            anchor = ' id="ai-panel"'
            desc = desc.replace("Geert Quint", profile("geert-quint", "Geert Quint"))
        if name == launch_title(t):
            anchor = ' id="dashboard-launch"'
        session_entries.append(f'<article class="session"{anchor}><div class="kind">{number}. {kind}</div><div><h3>{name}</h3><p>{desc}</p></div></article>')
    sessions = ''.join(session_entries)
    def speaker(slug, label): return f'<a href="speakers-{lang}.html#{slug}">{label}</a>'
    afternoon_items = [
        ("entrepreneurs-panel", t("Panel · 30 min","Panel · 30 min"), t("Ondernemers uit de leergang","Entrepreneurs from the programme"),
         t(f"Hoe ziet zakendoen met het onbekende eruit, en waar breng je AI in? {speaker('ron-foppen','Ron Foppen')} en {speaker('max-dammers','Max Dammers')} bespreken deze vragen vanuit hun eigen onderneming, onder leiding van een moderator uit de leergang. Eric Roosen is ook benaderd; zijn deelname is nog niet bevestigd.",f"What does doing business with the unknown look like, and where does AI come in? {speaker('ron-foppen','Ron Foppen')} and {speaker('max-dammers','Max Dammers')} discuss these questions from their own businesses, with a moderator from the programme. Eric Roosen has also been approached; his participation is awaiting confirmation.")),
        ("corporate-panel", t("Panel · 30 min","Panel · 30 min"), t("Spiritualiteit in een bedrijfsomgeving","Spirituality in a corporate setting"),
         t(f"Hoe blijf je de menselijke maat waarderen in een tijdperk van AI? {speaker('anne-smulders','Anne Smulders')} (Bloeij), {speaker('madelon-pfeiffer','Madelon Pfeiffer')} (Rabo Partnerships) en {speaker('willemieke-de-waal','Willemieke de Waal')} (Kennemer Duincampings) vertellen hoe zij spiritualiteit in de praktijk van hun werk gebruiken.",f"How do you keep valuing the human scale in an age of AI? {speaker('anne-smulders','Anne Smulders')} (Bloeij), {speaker('madelon-pfeiffer','Madelon Pfeiffer')} (Rabo Partnerships) and {speaker('willemieke-de-waal','Willemieke de Waal')} (Kennemer Duincampings) share how they bring spirituality into their daily work.")),
        ("closing-music", t("Afsluiting","Closing"), t("Muzikale afsluiting","Closing with music"),
         t("We sluiten de middag samen af met muziek.","The afternoon closes with music.")),
    ]
    afternoon = ''.join(f'<article class="session" id="{key}"><div class="kind">{kind}</div><div><h3>{title}</h3><p>{desc}</p></div></article>' for key,kind,title,desc in afternoon_items)
    b = t("Kasteel Nyenrode","Nyenrode Castle")
    dateshort=t("20 maart 2027","20 March 2027")
    labels=[b,t("Brug op het landgoed","The estate bridge"),t("Damherten op het landgoed","Fallow deer on the estate")]
    pics = ["castle.webp","bridge.webp","estate-deer.jpg"]
    photo_html = "".join(f'<img class="slide{" active" if i==0 else ""}" src="assets/{pic}" alt="{label}" data-label="{label}" {"fetchpriority=high" if i==0 else "loading=lazy"}>' for i,(pic,label) in enumerate(zip(pics,labels)))
    receipt = (f'<a class="btn navy" data-form-fallback href="{escape(FORM,quote=True)}">{t("Open het formulier in Google Forms","Open in Google Forms")}</a>' if FORM else f'<p class="notice">{t("Het deelnameformulier wordt hier beschikbaar zodra de inschrijving opent.","The participation form will appear here when registration opens.")}</p>')
    partner_marks = [
        ("logo.svg", "Nyenrode Business Universiteit", "https://www.nyenrode.nl/"),
        ("bae.svg", "De Buurt als Ecosysteem", BAE_URL),
        ("intercheese-holland.png", "Intercheese Holland", INTERCHEESE_URL),
        ("msr.png", "MSR / Academy of Management", MSR),
        ("european-spes.png", "European SPES Institute", EUROSPES),
    ]
    partner_strip = "".join(f'<li><a href="{url}">{partner_logo(asset, name)}</a></li>'
                            for asset, name, url in partner_marks)
    html=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="theme-color" content="#102c43"><meta name="description" content="{title} · {date} · Nyenrode Business Universiteit, Breukelen."><title>{title} | {subject} · Nyenrode</title><link rel="stylesheet" href="style.css"><script src="registration-config.js" defer></script><script src="site.js" defer></script></head><body>
    {header}
    <main id="main"><section class="hero" aria-label="{t('Symposium en landgoed','Symposium and estate')}"><div class="slides">{photo_html}</div><div class="shade"></div><div class="wrap herobody">
    <div class="hero-content">{tag('Symposium · '+subject)}<h1>{t('Zakendoen met','Doing business')}<br><em>{t('het onbekende','with the unknown')}</em></h1>
    <p>{t("Over niet-weten, transitie in ecosystemen, sterfelijkheidsbewustzijn en onderscheidingsvermogen in een tijdperk van kunstmatige intelligentie (AI).","On not knowing, transitions in ecosystems, awareness of mortality and discernment in an age of artificial intelligence (AI).")}</p><a class="btn cream" href="#programme">{t('Bekijk het programma','Explore the programme')}</a></div>
    <div class="gallery-controls"><span class="photo-caption" aria-live="polite">{b}</span><span class="counter">1 / 3</span><button data-step="-1" aria-label="{t('Vorige foto','Previous photograph')}">{icon('prev')}</button><button data-step="1" aria-label="{t('Volgende foto','Next photograph')}">{icon('next')}</button></div></div></section>
    <div class="factband"><div class="wrap facts">{''.join(f'<div class="fact">{icon(key)}<div><span>{head}</span><strong>{value}</strong></div></div>' for key,head,value in [('calendar',t('Datum','Date'),date),('clock',t('Tijd','Time'),t('10.00–15.00 uur','10:00–15:00')),('pin',visit,t('Landgoed Nyenrode, Breukelen','Nyenrode Estate, Breukelen'))])}</div></div>
    <section id="invitation" class="wrap intro"><div>{tag(invitation)}<h2>{t("Ruimte voor","Making room for")} <em>{t("niet-weten","uncertainty")}</em></h2>
    <p class="lead">{t("Hoe neem je een besluit als je nog niet weet wat wijs is? Op het landgoed van Nyenrode verkennen we die vraag met ondernemers, onderzoekers, studenten en mensen uit de praktijk.","How do you make a decision when you don’t yet know what wisdom asks of you? On the Nyenrode estate, entrepreneurs, researchers, students and practitioners will explore that question together.")}</p>
    <p>{t("We praten over wat ons drijft, wat we elkaar verschuldigd zijn en hoe dat terugkomt in het dagelijks werk. Iedereen is welkom, vanuit elke levensbeschouwing.","Spirituality enters the conversation through what gives work meaning, what we owe one another and how those commitments shape daily decisions. People of every worldview are welcome.")}</p><a class="textlink" href="invitation-{lang}.html">{t('Lees de uitnodiging van Sharda Nandram','Read Sharda Nandram’s invitation')}</a>{reading(t)}</div><figure class="estate-img"><img src="assets/bridge.webp" loading="lazy" alt="{labels[1]}"><figcaption>{labels[1]} · Breukelen</figcaption></figure></section>
    <section class="program block" id="programme"><div class="wrap">{tag(dateshort)}<div class="sectionhead"><h2>{t('Het programma','The programme')}</h2><div class="actionlinks"><a class="textlink" download href="flyers/symposium-{lang}.pdf">{icon("download")}{t("Symposiumflyer","Symposium flyer")} (PDF)</a><a class="textlink" download href="bens-{lang}.ics">{icon('calendar')}{t('Zet in mijn agenda','Add to my calendar')}</a></div></div>
    <div class="flow"><div><small>{t('Opening','Opening')}</small><h3>{t('Plenaire opening','Opening plenary')}</h3><p>{t('Koetshuis','Koetshuis (Coach House)')}</p></div><div><small>{t('Parallelprogramma','Parallel programme')}</small><h3><a href="#workshops">{t('Vijf workshops','Five workshops')}</a></h3><p>{t('Eén workshop per deelnemer','One workshop per participant')}</p><ul class="programme-workshops">{"".join(programme_workshops)}</ul></div><div><small>{t('Afsluiting','Closing')}</small><h3>{t('Plenaire afsluiting','Closing plenary')}</h3><p>{t('Koetshuis','Koetshuis (Coach House)')}</p></div></div>
    <h3 class="listtitle">{t("Ochtendplenair","Morning plenary")}</h3><div class="morning-sessions">{sessions}</div><h3 class="listtitle">{t("Middagplenair","Afternoon plenary")}</h3><div class="afternoon-sessions">{afternoon}</div><p class="muted">{t("De sessietijden en de workshopruimtes volgen.","Individual session times and workshop rooms will be announced.")}</p><a class="textlink" href="#organisation-showcase">{t("Voorgestelde presentaties in de pauze", "Proposed coffee-break showcase")}</a></div></section>
    <section class="wrap block" id="workshops">{tag(t('Parallelle sessies','Parallel sessions'))}<h2>{t('Vijf workshops','Five workshops')}</h2><p class="sectionintro">{t('Kies één thema om samen met anderen verder uit te diepen. De workshops vinden gelijktijdig plaats.','Choose one theme to explore in depth with other participants. The five workshops run at the same time.')}</p><nav class="workshop-chooser" aria-label="{t('Workshopkeuze','Workshop chooser')}"><ul>{''.join(choices)}</ul></nav><p class="chooser-action">{t('Tijd en zalen volgen.', 'Time and rooms will be announced.')} <a href="#registration">{t('Geef je voorkeur door bij aanmelding','Record your preference at registration')}</a>.</p><div class="workgrid">{workshop_cards}</div></section>
    {showcase(t)}
    <section class="wrap block" id="speakers"><h2>{t("Sprekers", "Speakers")}</h2>{speaker_directory(lang, "")}</section>
    {organising_team(lang, t)}
    {research_showcase(lang, t)}
    <section id="keynote-questions" class="wrap block research"><div>{tag("Keynote")}<h2>{t('Mens zijn in een','Being human in')} <em>{t('tijd van AI','the age of AI')}</em></h2><p>{t('De keynote verbindt drie vragen. Hoe luisteren we over wereldbeelden heen? Welke ruimte heeft een mens nodig om zelf te oordelen? En wat kunnen we met vertrouwen aan AI overlaten?','The keynote connects three questions. How do we listen across worldviews? What space does a person need to exercise judgement? And what can we responsibly entrust to AI?')}</p><a class="textlink" href="{PROFILE}">{t('Onderzoek van de leerstoel','Research from the Chair')}</a></div><div class="questions">{''.join(detail(h,'<p>'+v+'</p>') for h,v in questions)}</div></section>
    <section id="venue" class="venue estate-venue"><div class="estate-animals">
    <img src="assets/estate-deer.jpg" loading="lazy" alt="{t('Damherten in het gras','Fallow deer resting in the grass')}">
    <img src="assets/estate-peacock.webp" loading="lazy" alt="{t('Een blauwe pauw op het landgoed','A blue peacock on the estate')}">
    <img src="assets/estate-rhea.jpg" loading="lazy" alt="{t('Een nandoe in de hertenwei','A rhea in the deer meadow')}">
    <img src="assets/estate-duck.webp" loading="lazy" alt="{t('Wilde eend op landgoed Nijenrode','Mallard on the Nijenrode estate')}">
    </div><div class="wrap">{tag(t('Het landgoed','The estate'))}<h2>{t('Een dag op','A day at')} <em>Nyenrode</em></h2><p>{t('De plenaire opening en afsluiting vinden plaats in het Koetshuis.','The opening and closing plenaries take place in the Koetshuis (Coach House).')}</p><address>Straatweg 25, 3621 BG Breukelen</address><a class="btn cream" href="{CAMPUS}">{t('Locatie en route','Venue and directions')}</a></div></section>
    <section class="wrap campus-facts"><h3>{t("Kasteel en landgoed in cijfers","The castle and estate in numbers")}</h3><dl>
    <div><dt>{t("Bijna 60 hectare","Nearly 60 hectares")}</dt><dd>{t("Bosrijk landgoed in Breukelen","Wooded estate in Breukelen")}</dd></div>
    <div><dt>27</dt><dd>{t("Rijksmonumenten op het landgoed, waaronder het eendenhuisje","Listed monuments on the estate, including the duck house")}</dd></div>
    <div><dt>{t("Rond 1275","Around 1275")}</dt><dd>{t("Gerard Splinter van Ruwiel laat het eerste kasteel bouwen.","Gerard Splinter van Ruwiel commissions the first castle.")}</dd></div>
    <div><dt>{t("6e plaats","6th place")}</dt><dd>{t("In de campusselectie van BusinessBecause (2018), ‘World’s Most Amazing Business School Campuses’.","In the 2018 BusinessBecause selection of the world’s most amazing business school campuses.")}</dd></div>
    </dl><div class="poster-links"><a href="{t(CAMPUS, 'https://www.nyenrode.nl/en/about-us/about-nyenrode/locations/breukelen')}">{t("Over de campus","About the campus")}</a><a href="https://knnv.nl/fotoalbum/landgoed-nyenrode/">{t("Het kasteel en de natuur","Castle and wildlife")}</a><a href="https://www.nyenrode.nl/nieuws/n/gerestaureerd-monumentaal-eendenhuis-terug-op-landgoed-nijenrode">{t("Het monumentale eendenhuis","The historic duck house")}</a><a href="https://www.nyenrode.nl/nieuws/n/nyenrode-in-top-10-%27world%27s-most-amazing-business-school-campuses%27">BusinessBecause · 2018</a></div></section>
    <section id="resources" class="wrap block info"><div>{tag(t('Voor bezoekers','Visitor information'))}<h2>{t('Nieuws & downloads','News & downloads')}</h2></div><div>
    {detail(t("Symposium- en workshopflyers","Symposium and workshop flyers"), '<ul class="flyer-list">'+''.join(flyer_items)+'</ul>')}
    {detail(t('Programma en agenda','Programme and calendar'),f'<p>{t("Bewaar het programma of voeg de bijeenkomst toe aan je agenda.","Save the programme or add the gathering to your calendar.")}</p><div class="actionlinks"><a href="https://drive.google.com/file/d/1-DP7dmfY5LDp3KN-YmiqewN9jup3X1bM/view">{t("Originele poster (NL)","Original poster (Dutch)")}</a><a href="programme-{lang}.html">{t("Printbaar programma","Printable programme")}</a><a href="bens-{lang}.ics" download>{t("Agendabestand (.ics)","Calendar file (.ics)")}</a></div>')}
    <nav class="actionlinks event-links" aria-label="{t('Symposiumverslag','Symposium coverage')}"><a href="live-blog-{lang}.html">{t('Liveblog','Live Blog')}</a><a href="outcomes-{lang}.html">{t('Opbrengsten & vervolg','Outcomes & follow-up')}</a></nav>
    {detail(t('Beeldmateriaal en terugblik','Films and follow-up'),f'<p>{t("Er is nog geen documentaire of opname aangekondigd. Na de bijeenkomst vind je hier eventuele verslagen en beschikbaar gesteld materiaal.","A documentary or recording has yet to be announced. Any released reports and materials will be listed here after the gathering.")}</p>')}
    {detail(t("Onderzoek en toegang tot de vier websites","Research and access to the four sites"), f'<p>{t("Zoek in Spirituality in Management naar publicaties over een vraag uit je eigen werk. SiM, RuR, IST en II delen één toegangscode.", "Search Spirituality in Management for publications on a question from your own work. SiM, RuR, IST and II share one access code.")}</p><a href="https://sim.omrise.net">{t("Vraag de code aan op sim.omrise.net","Request the code at sim.omrise.net")}</a> · <a href="#dashboard-launch">{t("Bekijk de vier websites","Explore the four sites")}</a>')}
    </div></section>
    {notes_section}
    <section id="registration" class="register block"><div class="wrap register-inner"><div>{tag(t('Deelname','Participation'))}<h2>{t('Aanmelden voor','Join the')} <em>{t('het symposium','symposium')}</em></h2><p>{date} · 10.00–15.00 · Breukelen</p>
    <p><strong>{t('Deelnamekosten','Participation fee')} &euro;240</strong><br>{t('Na het indienen van het aanmeldformulier ontvangt u een factuur voor dit bedrag.','After you submit the registration form, you will receive an invoice for this amount.')}</p></div><div>{receipt}<a class="textlink" download href="bens-{lang}.ics">{t('Bewaar de datum','Save the date')}</a></div></div>{embedded_form}</section>
    <section id="partners" class="wrap partners"><div class="partner-intro"><div><h2>{t("Organisatie &amp; partners","Organisers &amp; partners")}</h2>
    <p>{t('Een initiatief van de','An initiative of the')} <strong>{t('Leerstoel Business &amp; Spiritualiteit','Chair of Business &amp; Spirituality')}</strong>, Nyenrode Business Universiteit.</p>
    <p>{t('Mede mogelijk gemaakt door','With support from')} <strong><a href="{INTERCHEESE_URL}">Intercheese Holland</a></strong>.</p></div>
    <a class="textlink" href="partners-{lang}.html">{t("Bekijk de partners","Meet the partners")} <span aria-hidden="true">→</span></a></div>
    <ul class="partner-strip">{partner_strip}</ul>
    <p class="partner-resources"><span>De Buurt als Ecosysteem</span><a href="{BAE_URL}">bae.omrise.net</a><a href="{BAE_PROJECT_URL}">debuurtalsecosysteem.nl</a></p></section></main>
    {footer}</body></html>'''
    (OUT / t("index.html","en.html")).write_text(html,encoding="utf-8")
    header, footer = navigation(lang, "programme")
    printable=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="style.css"><title>{prog} · {title}</title><script src="site.js" defer></script></head><body>{header}<main id="main" class="wrap print"><a href="{t('index.html','en.html')}#resources">{subject}</a><h1>{title}</h1><p>{date} · 10.00–15.00<br>Nyenrode Business Universiteit · Straatweg 25, Breukelen</p><button class="btn navy" onclick="window.print()">{t('Afdrukken of bewaren als PDF','Print or save as PDF')}</button><h2>{t('Ochtendplenair in het Koetshuis','Morning plenary in the Koetshuis (Coach House)')}</h2>{sessions}<h2>{t('Vijf parallelle workshops','Five parallel workshops')}</h2>{workshop_cards}<h2>{t("Middagplenair","Afternoon plenary")}</h2>{afternoon}<p>{t('Programmavoorzitter','Programme chair')} · Prof. dr. Sharda Nandram · Nyenrode Business Universiteit.</p></main>{footer}</body></html>'''
    (OUT/f"programme-{lang}.html").write_text(printable,encoding="utf-8")
    ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//BenS//Symposium//EN","CALSCALE:GREGORIAN","BEGIN:VEVENT","UID:bens-symposium-20270320@nyenrode.nl","DTSTAMP:20261125T120000Z","DTSTART:20270320T090000Z","DTEND:20270320T140000Z","SUMMARY:"+subject+" - "+title,"LOCATION:Koetshuis - Nyenrode\\, Straatweg 25\\, Breukelen","END:VEVENT","END:VCALENDAR"]
    (OUT/f"bens-{lang}.ics").write_bytes(("\r\n".join(ics)+"\r\n").encode())

if __name__ == "__main__":
    for language in ["nl","en"]:
        build(language)
        pages(OUT, language, FORM)
    # A verified source URL keeps the page usable until a local copy is available.
    for filename in OUT.glob("*.html"):
        content = filename.read_text(encoding="utf-8")
        for asset, (url, _, _) in SOURCES.items():
            if not (OUT / "assets" / asset).exists():
                content = content.replace(f'src="assets/{asset}"', f'src="{escape(url,quote=True)}"')
        filename.write_text(content,encoding="utf-8")
