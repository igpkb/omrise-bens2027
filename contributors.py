"""Confirmed contributors and their symposium roles."""
import json
from html import escape
from pathlib import Path

from gathering import ATLAS_LINK, BAE_LINKS

NAMES = {
    "henk-van-beek": "Henk van Beek",
    "sharda-nandram": "Prof. dr. Sharda Nandram",
    "puneet-bindlish": "Puneet Bindlish",
    "geert-quint": "Geert Quint",
    "jos-de-blok": "Jos de Blok",
    "monique-runge": "Monique Runge",
}

ORCIDS = {
    "puneet-bindlish": "0000-0001-5026-2648",
    "sharda-nandram": "0000-0003-2090-3840",
}

# Organisation logos supplied by contributors: asset in dist, name, website, pixel size.
ORG_LOGOS = {
    "monique-runge": ("assets/twinmore.png", "TwinMore", "https://www.twinmoreconsulting.com/", 480, 311),
}


def org_logo(key):
    """Linked organisation logo for a contributor, or nothing when none was supplied."""
    if key not in ORG_LOGOS:
        return ""
    asset, name, url, width, height = ORG_LOGOS[key]
    return (f'<a class="org-logo" href="{url}"><img src="{asset}" alt="{name}" '
            f'width="{width}" height="{height}" loading="lazy"></a>')


def speaker_directory(lang, home):
    def t(nl, en): return nl if lang == "nl" else en
    def workshop(slug, label): return f'<a href="{home}#workshop-{slug}">{label}</a>'
    panel = f'<a href="{home}#bae-panel">{t("plenair BAE-panel", "BAE plenary panel")}</a>'
    breathing = workshop("breathing", t("Geavanceerde ademtechnieken", "Advanced breathing techniques"))
    tech = workshop("technology", t("Technologie &amp; AI", "Technology &amp; AI"))
    faculty = f'https://www.nyenrode.nl/{t("faculteit-en-onderzoek/personen","en/faculty-research/persons")}/p/'
    mortality = workshop("mortality", t("Workshop 1 · Sterfelijkheidsbewustzijn", "Workshop 1 · Mortality awareness"))
    people = [
        ("geert-quint", "assets/geert-quint.jpg", t("ICT en organisatie", "ICT and organisations"),
         "Intellicare", "https://www.intellicare.nl/", "https://nl.linkedin.com/in/geert-quint",
         t("Geert Quint werkt bij Intellicare op het snijvlak van ICT en organisatie. Voor deze workshop put hij uit zijn wiskundig onderzoek en zijn werk aan het platform Topics AI.",
           "Geert Quint works at the intersection of ICT and organisations at Intellicare. He brings his mathematical research and his work on the Topics AI platform to this workshop."),
         t(f"Samen met Puneet Bindlish begeleidt hij Workshop 4, {tech}. Deelnemers onderzoeken wanneer zij een AI-advies kunnen volgen, wanneer zij het moeten bevragen en wie voor het besluit verantwoordelijk is.",
           f"He co-leads Workshop 4, {tech}, with Puneet Bindlish. Participants explore when to follow an AI recommendation, when to question it and who takes responsibility for the decision.")),
        ("jos-de-blok","assets/jos-de-blok.jpg",t("Verpleegkundige en oprichter","Nurse and founder"),
         "Buurtzorg","https://www.buurtzorg.com/our-story","https://nl.linkedin.com/in/jos-de-blok-09685b84",
         t("Jos de Blok richtte Buurtzorg op vanuit zijn ervaring in de wijkverpleging. Kleine, zelfsturende teams stemmen er de zorg af met cliënten en hun omgeving.","Drawing on his experience as a community nurse, Jos de Blok founded Buurtzorg, where small self-managing teams organise care with clients and the people around them."),
         t(f"In het {panel} bespreekt hij met gespreksleider Sharda Nandram wie bij veranderingen in de wijkzorg over de volgende stap beslist.",f"In the {panel}, he and moderator Sharda Nandram discuss who decides what happens next when neighbourhood care changes.")),
        ("monique-runge","assets/monique-runge.jpg",t("Oprichter","Founder"),"TwinMore","https://www.twinmoreconsulting.com/","https://nl.linkedin.com/in/monique-kleinveld-runge",
         t("Monique Runge helpt organisaties om mensen en AI te laten samenwerken in hun bedrijfsprocessen. In ‘Maktub’, haar hoofdstuk in het symposiumboek, beschrijft ze de betekenis van De Alchemist voor haar eigen werk.","Monique Runge helps organisations bring people and AI together in their operations. In ‘Maktub’, her chapter in the symposium book, she reflects on what reading The Alchemist meant for her own work."),
         workshop("shepherd",t("Workshop 5 · AI weet het. En jij?","Workshop 5 · AI knows. Do you?"))),
        ("sharda-nandram", "assets/sharda.webp",
         t("Hoogleraar Business & Spiritualiteit", "Full Professor of Business & Spirituality"),
         "Nyenrode Business Universiteit",faculty+"sharda-nandram","https://nl.linkedin.com/in/shardanandram/nl",
         t("Sharda Nandram onderzoekt hoe intuïtie, waarden en verschillende vormen van kennis meewegen in beslissingen op het werk.", "Sharda Nandram studies the part that intuition, values and different ways of knowing play in decisions at work."),
         t(f"Programmavoorzitter, begeleider van de workshop {breathing} en gespreksleider van het {panel}.", f"Gathering chair, facilitator of {breathing} and moderator of the {panel}.")),
        ("puneet-bindlish","https://www.nyenrode.nl/images/default-source/people/faculty-members/puneet-bidlish-.jpg?sfvrsn=cf6a2513_3",
         t("Universitair hoofddocent", "Associate Professor"),"Nyenrode Business Universiteit",faculty+"puneet-bindlish","https://nl.linkedin.com/in/puneetbindlish",
         t("Puneet Bindlish onderzoekt ethiek, leiderschap en besluitvorming. Hij doceert ook aan de Vrije Universiteit Amsterdam en verkent hoe mensen met verschillende wereldbeelden samen tot een oordeel komen.", "Puneet Bindlish studies ethics, leadership and organisational decisions. He also teaches at Vrije Universiteit Amsterdam and explores how people with different worldviews reach a judgement together."),
         t(f"Begeleidt samen met Geert Quint Workshop 4, {tech}. De workshop vraagt wie verantwoordelijkheid draagt wanneer een organisatie op een AI-advies handelt.", f"Co-leads Workshop 4, {tech}, with Geert Quint. The workshop asks who takes responsibility when an organisation acts on an AI recommendation.")),
    ]
    cards = {}
    sort_names = {"geert-quint":"Quint", "jos-de-blok":"Blok", "monique-runge":"Runge", "sharda-nandram":"Nandram", "puneet-bindlish":"Bindlish"}
    for key, portrait, title, org, org_url, linkedin, bio, event in people:
        image = f'<img class="speaker-photo" src="{portrait}" alt="{NAMES[key]}" loading="lazy">' if portrait else ""
        orcid = (f' <a class="textlink" href="https://orcid.org/{ORCIDS[key]}" aria-label="ORCID – {NAMES[key]}">ORCID</a>'
                 if key in ORCIDS else "")
        invite = f' <a class="textlink" href="invitation-{lang}.html">{t("Lees haar uitnodiging","Read her invitation")}</a>' if key == "sharda-nandram" else ""
        cards[sort_names[key]] = f'''<article class="speaker-entry" id="{key}">
            <div class="speaker-heading">{image}<div><h3>{NAMES[key]}</h3>
            <p>{title}<br><a href="{org_url}">{org}</a></p>{org_logo(key)}</div></div>
            <details open><summary>{t("Profiel en bijdrage", "Profile and session")}<i aria-hidden="true"></i></summary>
            <p>{bio}</p><p>{event}</p>
            <div class="aside-links"><a class="textlink" href="{linkedin}" aria-label="LinkedIn · {NAMES[key]}">LinkedIn</a>{orcid}{invite}</div></details></article>'''
    cards["Beek"] = f'''<article class="speaker-entry" id="henk-van-beek">
        <div class="speaker-heading" id="hank-van-beek"><img class="speaker-photo" src="assets/henk-van-beek.jpg" alt="Henk van Beek" loading="lazy"><div><h3>{NAMES["henk-van-beek"]}</h3><p>{mortality}</p></div></div>
        <details open><summary>{t("Profiel en bijdrage", "Profile and session")}<i aria-hidden="true"></i></summary>
        <p>{t("Henk van Beek onderzocht als MMBA-deelnemer onder begeleiding van Sharda Nandram het sterfelijkheidsbewustzijn in familiebedrijven. Met de deelnemers onderzoekt hij wat het besef van de eigen eindigheid betekent voor loslaten, opvolging en nalatenschap in familiebedrijven.",
        "As an MMBA participant, Henk van Beek researched mortality awareness in family businesses under Sharda Nandram’s supervision. With participants, he explores how facing one’s own mortality shapes decisions about letting go, succession and legacy in family businesses.")}</p>
        <p>{t("Sharda wil ook deelnemen aan dit gesprek. Haar bijdrage hangt af van de planning van haar ademworkshop.", "Sharda hopes to join this discussion. Her participation depends on the timing of her breathing workshop.")}</p>
        <div class="aside-links"><a class="textlink" href="https://www.linkedin.com/in/henk-van-beek-568002b8/" aria-label="LinkedIn — Henk van Beek">LinkedIn</a></div></details></article>'''
    cards["Lerende Buurt"] = f'''<article class="speaker-entry" id="bae-practitioners">
        <div class="speaker-heading"><img class="speaker-photo" style="object-fit:contain" src="assets/bae.svg" alt="De Buurt als Ecosysteem" loading="lazy"><div><h3>{ATLAS_LINK}</h3>
        <p>Workshop 3 · De Buurt als Ecosysteem</p></div></div>
        <details open><summary>{t("Over de workshop","About the workshop")}<i aria-hidden="true"></i></summary>
        <p>{t("In de parallelle workshop verken je met de atlas van de Lerende Buurt hoe andere landen zorg in en met de buurt regelen.", "In the parallel workshop, the Lerende Buurt atlas helps you explore how other countries organise care in and with neighbourhoods.")}</p>
        <p>{BAE_LINKS}</p><a class="textlink" href="{home}#workshop-bae">{t("Bekijk de BAE-workshop","Explore the BAE workshop")}</a></details></article>'''
    pending = t("Deelname nog niet bevestigd", "Participation awaiting confirmation")
    star = f'<sup class="pending-mark" aria-label="{pending}" title="{pending}">*</sup>'
    sessions = {
        "transition": ("bae-panel", t("Transitie met Jos de Blok", "Transition with Jos de Blok")),
        "ai": ("ai-panel", t("Menselijk onderscheidingsvermogen in een tijd van AI", "Human discernment in an age of AI")),
        "family": ("workshop-mortality", t("Workshop 1 · Sterfelijkheidsbewustzijn", "Workshop 1 · Mortality awareness")),
        "entrepreneurs": ("entrepreneurs-panel", t("Ondernemers uit de leergang", "Entrepreneurs from the programme")),
        "corporate": ("corporate-panel", t("Spiritualiteit in een bedrijfsomgeving", "Spirituality in a corporate setting")),
    }
    participants = json.loads(Path(__file__).with_name("proposed-speakers.json").read_text("utf-8"))
    for person in participants:
        name = person["name"]
        target, label = sessions[person["session"]]
        photo = person.get("portrait")
        if photo:
            visual = f'<img class="speaker-photo" src="{escape(photo, quote=True)}" alt="{name}" loading="lazy">'
        else:
            initials = name[0] + (person["sort"][0] if person.get("profile") or person.get("confirmed") else "")
            visual = f'<span class="speaker-initials" aria-hidden="true">{initials}</span>'
        org = f'<p>{escape(person["organisation"])}</p>' if "organisation" in person else ""
        if person.get("organisation_url"):
            org = f'<p><a href="{escape(person["organisation_url"], quote=True)}">{escape(person["organisation"])}</a></p>'
        description = f'<p>{escape(person[lang])}</p>' if lang in person else ""
        if "profile" in person:
            profile_label = t("Bekijk profiel", "View profile")
            profile = f'<a class="textlink" href="{person["profile"]}">{profile_label}</a>'
        elif person.get("confirmed"):
            profile = t("Foto en profiel volgen.", "Photo and profile to follow.")
        else:
            profile = t("Profiel volgt.", "Profile to follow.")
        credits = ""
        if person.get("credit"):
            credits = f' <a class="textlink" href="{person["credit"]}">{t("Fotobron", "Photo source")}</a>'
        slug = name.lower().replace(" ", "-")
        mark = "" if person.get("confirmed") else star
        cards[person["sort"]] = f'''<article class="speaker-entry" id="{slug}">
            <div class="speaker-heading">{visual}<div><h3>{name}{mark}</h3>{org}</div></div>
            <details open><summary>{t("Profiel en bijdrage","Profile and session")}<i aria-hidden="true"></i></summary>
            {description}<p><a href="{home}#{target}">{label}</a></p><div class="aside-links">{profile}{credits}</div></details></article>'''
    note = t("Organisaties van voorgestelde alumni zijn vermeld zoals opgegeven tijdens de leergang.",
             "Affiliations for proposed alumni are those recorded during the programme.")
    entries = "".join(cards[key] for key in sorted(cards, key=str.casefold))
    return f'<p class="speaker-legend"><strong>* {pending}.</strong> {note}</p><div class="speaker-directory">{entries}</div>'
