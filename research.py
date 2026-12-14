"""Generate both bilingual collections from the same publication card."""
import json
from html import escape
from pathlib import Path

from gathering import BAE_URL, II_URL, IST_URL, RUR_URL, SIM_URL


def platform_cards(lang, t):
    platforms = [
        (SIM_URL, "Spirituality in Management", "assets/platforms/sim.webp",
         t("Volg hoe spiritualiteit in de managementliteratuur wordt onderzocht, per jaar en per tijdschrift.",
           "Trace how research on spirituality in management has developed across years and journals.")),
        (RUR_URL, "Rethinking the University", "assets/platforms/rur.webp",
         t("Ontdek hoe universiteiten verschillende manieren van kennen kunnen verbinden in onderwijs en onderzoek.",
           "Explore how universities can bring different ways of knowing into teaching and research.")),
        (IST_URL, "Integrating Simplification", "assets/platforms/ist.webp",
         t("Onderzoek aan de hand van Buurtzorg hoe teams hun werk eenvoudiger kunnen organiseren.",
           "Explore how teams can simplify the way they organise their work through the example of Buurtzorg.")),
        (II_URL, "Understanding Integrative Intelligence", "assets/platforms/ii.webp",
         t("Ontdek hoe integratieve intelligentie mensen helpt verschillende perspectieven mee te wegen in een besluit.",
           "Explore how integrative intelligence can help people draw on different perspectives when making a decision.")),
        (BAE_URL, "De Buurt als Ecosysteem", "assets/workshop-bae.webp",
         t("Vergelijk met de atlas van de Lerende Buurt hoe buurten wereldwijd hun zorg organiseren.",
           "Use the Community Nursing Atlas to compare how neighbourhoods around the world organise care.")),
    ]
    cards = []
    for url, name, image, description in platforms:
        domain = url.removeprefix("https://")
        flyer = f'flyers/platform-{domain.split(".")[0]}-{lang}.pdf'
        download = t("Download de flyer", "Download flyer")
        cards.append(f'''<article class="research-poster platform-card">
            <a class="platform-heading" href="{url}"><span class="poster-cover"><img src="{image}" alt="" loading="lazy"></span>
            <h4>{name}</h4></a><p>{description}</p>
            <div class="poster-links"><a href="{url}">{domain}</a>
            <a download href="{flyer}" aria-label="{download} · {name} (PDF)">{download} (PDF)</a></div></article>''')
    return '<div class="poster-grid platform-grid">' + "".join(cards) + '</div>'


def research_showcase(lang, t):
    def card(item):
        slug = item["slug"]
        base = f"assets/research-posters/{lang}/{slug}"
        title = escape(item["title"])
        publication = item.get("publication") or item["url"]
        links = [
            (base + "-web.pdf", t("Lees de poster (PDF)", "Read poster (PDF)")),
            (base + "-a0.pdf", t("A0 liggend (PDF)", "A0 landscape (PDF)")),
            (base + "-a3.pdf", t("A3 staand (PDF)", "A3 portrait (PDF)")),
            (publication, t("Publicatie", "Publication")),
        ]
        if "summary_url" in item:
            links.append((item["summary_url"], t("Toelichting van de auteur", "Author’s summary")))
        actions = "".join(f'<a href="{escape(url,quote=True)}">{label}</a>' for url, label in links)
        journal = f'<br><cite>{escape(item["journal"])}</cite> · {item["year"]}' if "journal" in item else ""
        return f'''<article class="research-poster" id="poster-{slug}">
            <a class="poster-cover" href="{base}-web.pdf" aria-label="{t("Open de poster","Open poster")} – {title}">
            <img src="{base}.jpg" loading="lazy" alt=""></a>
            <h4 lang="en"><a href="{escape(publication,quote=True)}">{title}</a></h4>
            <p class="poster-authors">{escape(item["authors"])}{journal}</p>
            <p>{escape(item[lang])}</p><div class="poster-links">{actions}</div></article>'''

    def collection(filename):
        items = json.loads(Path(__file__).with_name(filename).read_text("utf-8"))
        return '<div class="poster-grid">' + "".join(card(item) for item in items) + '</div>'

    return f'''<section class="wrap block" id="research"><h2>{t("Ons onderzoek","Our research")}</h2>
        <p class="sectionintro">{t("Hoe neem je een besluit als je de uitkomst nog niet kent? Sharda Nandram en haar collega's onderzoeken die vraag met ondernemers, zorgteams en mensen die besluiten nemen over technologie.",
        "How do you make a decision when the outcome is still uncertain? Sharda Nandram and her colleagues explore that question through research on entrepreneurs, care teams and decisions about technology.")}</p>
        <section class="research-platforms"><h3>{t("Onderzoeksplatforms", "Research platforms")}</h3>
        {platform_cards(lang, t)}
        <p class="platform-access">{t("Vraag de gedeelde toegangscode voor SiM, RuR, IST en II aan via", "Request the shared access code for SiM, RuR, IST and II at")} <a href="{SIM_URL}">sim.omrise.net</a>.</p></section>
        <h3>{t("Onderzoeksposters", "Research posters")}</h3>{collection("research-posters.json")}
        <h3 class="listtitle">{t("Artikelen bij het symposium", "Articles for the symposium")}</h3>{collection("research-articles.json")}
        <div class="poster-links"><a href="https://research.vu.nl/en/persons/sharda-nandram-2/publications/">{t("Meer publicaties van Sharda Nandram bij de VU", "More publications by Sharda Nandram at VU Amsterdam")}</a></div>
        <div class="poster-links"><a href="#dashboard-launch">{t("Gezamenlijke lancering van SiM, RuR, IST en II", "Joint launch of SiM, RuR, IST and II")}</a></div></section>'''

