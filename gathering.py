"""Participant information and editorial material for the gathering."""

from html import escape

WORKSHOP_CODES = {
    "mortality": (1, "#187A4B"),
    "breathing": (2, "#B94325"),
    "bae": (3, "#5B51A8"),
    "technology": (4, "#176C8B"),
    "shepherd": (5, "#865114"),
}


def workshop_badge(slug):
    number, colour = WORKSHOP_CODES[slug]
    return f'<span class="workshop-badge" style="--workshop-colour:{colour}">Workshop {number}</span>'

BAE_URL = "https://bae.omrise.net"
ATLAS_URL = BAE_URL + "/#nursing"
ATLAS_LINK = f'<a href="{ATLAS_URL}">Lerende Buurt (Community Nursing Atlas)</a>'
BAE_PROJECT_URL = "https://debuurtalsecosysteem.nl/"
BAE_LINKS = " · ".join(f'<a href="{url}">{url}</a>' for url in (BAE_URL, BAE_PROJECT_URL))
SIM_URL = "https://sim.omrise.net"
RUR_URL = "https://rur.omrise.net"
IST_URL = "https://ist.omrise.net"
II_URL = "https://ii.omrise.net"
LAUNCH_URLS = (SIM_URL, RUR_URL, IST_URL, II_URL)


def launch_title(t):
    return t("Hoe kan spiritualiteit op het werk vorm krijgen?", "What might spirituality look like at work?")


def launch_description(t):
    intro = t(
        "In deze plenaire sessie lanceren we Spirituality in Management (SiM) samen met RuR, IST en II. Neem een vraag uit je eigen werk als vertrekpunt. Wat helpt je bij een lastig besluit? Welke stemmen wil je in je team horen? Wat zou je anders inrichten in je organisatie?",
        "In this plenary session we launch Spirituality in Management (SiM) alongside RuR, IST and II. Bring a question from your own work. What guides you through a difficult decision? Whose voice would you like to hear in your team? What might you change about the way your organisation works?"
    )
    links = " · ".join(f'<a href="{url}">{url.removeprefix("https://")}</a>' for url in LAUNCH_URLS)
    request = t("Vraag de toegangscode aan via", "Request the access code at")
    shared = t("Met dezelfde code krijg je toegang tot alle vier de websites.", "The same code gives you access to all four sites.")
    return f'{intro}<br><br>{links}<br>{request} <a href="{SIM_URL}">sim.omrise.net</a>. {shared}'


def reading(t):
    pdf = "https://www.nyenrode.nl/docs/default-source/faculty/oraties/" + t(
        "oratie_shardra-nandram-nl.pdf?sfvrsn=fd086a13_9",
        "oratie_shardra-nandram-en.pdf?sfvrsn=ba086a13_11",
    )
    title = t("Spiritualiteit: de discipline voor zakendoen met het onbekende",
              "Spirituality: The Discipline for Doing Business with the Unknown")
    return f'''<aside class="reading" id="reading">
        <h3>{t("Vooraf te lezen", "Before the gathering")}</h3>
        <p>{t("In haar oratie vraagt Sharda Nandram hoe we kunnen handelen als we maar een deel van de situatie overzien.",
              "In her inaugural lecture, Sharda Nandram asks how we can act when we can see only part of the picture.")}</p>
        <p><a href="{pdf}"><cite>{title}</cite> (PDF)</a></p>
        <p>{t("Breng als je wilt één besluit mee waarover je nog twijfelt. Wat zou je willen weten voordat je de volgende stap zet?",
              "If you like, bring one decision you still feel uncertain about. What would you want to know before taking the next step?")}</p></aside>'''


def organising_team(lang, t):
    marije_profile = t(
        "https://www.nyenrode.nl/faculteit-en-onderzoek/faculteitsleden/p/marijetewater",
        "https://www.nyenrode.nl/en/faculty-and-research/faculty/p/marije-te-water",
    )
    return f'''<section class="wrap block gathering-section" id="organising-team">
        <h2>{t("Organisatieteam", "Organising team")}</h2><dl class="team-list">
        <dt>{t("Teamleden", "Team members")}</dt>
        <dd><ul class="organiser-names">
        <li><a href="speakers-{lang}.html#sharda-nandram">Prof. dr. Sharda Nandram</a> ({t("programmavoorzitter", "programme chair")})</li>
        <li><a href="speakers-{lang}.html#puneet-bindlish">Puneet Bindlish</a></li>
        <li>Marije te Water-van der Neut</li>
        </ul></dd>
        <dt>{t("Met dank aan", "With thanks to")}</dt>
        <dd>{t("We bedanken de alumni van eerdere lichtingen van de leergang Business &amp; Spiritualiteit voor hun hulp bij het organiseren van dit symposium.",
               "We thank alumni from past cohorts of the Business &amp; Spirituality programme for helping us organise this symposium.")}</dd>
        <dt>{t("Initiatiefnemer", "Convened by")}</dt>
        <dd>{t("Leerstoel Business &amp; Spiritualiteit, Nyenrode Business Universiteit",
               "Chair of Business &amp; Spirituality, Nyenrode Business Universiteit")}</dd>
        <dt>{t("Inhoudelijke vragen", "Programme enquiries")}</dt>
        <dd>Prof. dr. Sharda Nandram<br><a href="mailto:s.nandram@nyenrode.nl?subject=BenS%20Symposium%20-%2020%20March%202027">s.nandram@nyenrode.nl</a></dd>
        <dt>{t("Logistieke vragen", "Logistics enquiries")}</dt>
        <dd><a href="{marije_profile}">Marije te Water-van der Neut</a><br>
        {t("Secretaresse", "Secretary")} · Department Entrepreneurship, Governance &amp; Stewardship<br>
        <a href="mailto:M.tWater@nyenrode.nl?subject=BenS%20Symposium%20-%2020%20March%202027">M.tWater@nyenrode.nl</a></dd>
        </dl></section>'''


def showcase(t):
    return f'''<section class="program block" id="organisation-showcase"><div class="wrap">
        <h2>{t("Organisaties in de praktijk", "Organisation showcase")}</h2>
        <p class="sectionintro">{t("Voorstel voor de koffiepauze. Deelname van de teams, tijd en locatie worden nog afgestemd.",
                                   "Proposed for a coffee break. The teams’ participation, time and location still need confirmation.")}</p>
        <div class="showcase-grid"><article><h3>De Buurt als Ecosysteem</h3>
        <p>{t("Het idee is om met een praktijkmens uit het BAE-project één zorgbesluit te bespreken. Wat doe je als een bewoner en een zorgverlener verschillende prioriteiten hebben?",
              "The idea is to explore one care decision with a neighbourhood practitioner. What would you do if a resident and a care professional had different priorities?")}</p>
        <p>{BAE_LINKS}</p><a class="textlink" href="#workshop-bae">{t("Bekijk de BAE-workshop", "Explore the BAE workshop")}</a></article>
        <article><h3>Spirituality in Management</h3>
        <p>{t("Een voorgestelde demonstratie na de plenaire lancering. Zoek samen met het onderzoeksteam op een thema uit je eigen werk en bekijk hoe dat in de managementliteratuur terugkomt.",
              "A proposed demonstration after the plenary launch. Try a search with the research team and see how a question from your own work appears in the management literature.")}</p>
        <a class="textlink" href="#dashboard-launch">{t("Bekijk de plenaire lancering", "Explore the plenary launch")}</a></article></div>
        <p class="showcase-contact">{t("Wil je jouw organisatie tijdens het symposium presenteren?", "Would you like to showcase your organisation at the symposium?")}
        <a href="#organising-team">{t("Neem contact op met het organisatieteam", "Contact the organisers")}</a>.</p>
        </div></section>'''


def workshop_question(slug, t):
    return {
        "shepherd": t("Waar wil je zelf richting geven als AI een antwoord aanreikt?", "Where do you want to set the direction when AI offers an answer?"),
        "mortality": t("Welk gesprek over opvolging stel je uit?", "What conversation about succession are you putting off?"),
        "breathing": t("Wat merk je aan je adem als je onder druk moet beslissen?", "What happens to your breathing when you have to decide under pressure?"),
        "bae": t("Wat kan jouw buurt leren van zorg in Kerala of Denemarken?", "What could your neighbourhood learn from care in Kerala or Denmark?"),
        "technology": t("Wanneer zou je een AI-advies ter discussie stellen?", "When would you challenge an AI recommendation?"),
    }[slug]


def takeaways(out, lang, t, workshop_titles, notes):
    labels = [t("Een inzicht", "One insight"), t("Een open vraag", "One open question"),
              t("Iets om op het werk te proberen", "One thing to try at work")]
    template_name = f"workshop-notes-{lang}.txt"
    template = [t("BenS · Terugblik op de workshops", "BenS · Workshop takeaways"), "20 March 2027" if lang == "en" else "20 maart 2027",
                t("Voor de begeleider: vul het onderdeel van je eigen workshop in en deel het met het organisatieteam.",
                  "For facilitators: complete your workshop’s section and share it with the organising team.")]
    articles = []
    for slug, title in workshop_titles.items():
        template.extend([title, *(label + "\n\n____________________" for label in labels)])
        if slug in notes:
            fields = "".join(f"<dt>{label}</dt><dd>{escape(notes[slug][key][lang])}</dd>"
                             for label, key in zip(labels, ["insight", "question", "practice"]))
            articles.append(f'<article><h3>{escape(title)}</h3><dl>{fields}</dl></article>')
    (out / template_name).write_text("\n\n".join(template) + "\n", encoding="utf-8-sig")
    return f'''<section id="workshop-takeaways" class="wrap block gathering-section">
        <h2>{t("Terugblik op de workshops", "Workshop takeaways")}</h2>
        <p class="sectionintro">{t("Na 20 maart vind je hier de bijdragen van de workshopbegeleiders zodra ze beschikbaar zijn. Elke bijdrage bevat één inzicht, één open vraag en iets om op het werk te proberen.",
                                   "After 20 March, facilitators’ notes will appear here as they become available. Each workshop will share one insight, one open question and one thing to try at work.")}</p>
        <div class="takeaway-notes">{"".join(articles)}</div>
        <a class="textlink" download href="{template_name}">{t("Werkblad voor workshopbegeleiders (TXT)", "Download the facilitator worksheet (TXT)")}</a></section>'''
