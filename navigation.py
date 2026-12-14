"""Navigation shared by every HTML page, including the online print programme."""

def event_name(lang):
    return "Business en Spiritualiteit 2027" if lang == "nl" else "Business and Spirituality 2027"


def navigation(lang, page=""):
    def t(nl, en):
        return nl if lang == "nl" else en

    def filename(slug, language):
        if slug:
            return f"{slug}-{language}.html"
        return "index.html" if language == "nl" else "en.html"

    home = filename("", lang)
    registration = t("Aanmelden", "Register")
    sections = [
        ("invitation", "Symposium"), ("programme", t("Programma", "Programme")),
        ("workshops", "Workshops"), ("speakers", t("Sprekers", "Speakers")),
        ("research", t("Onderzoek", "Research")), ("venue", t("Locatie", "Venue")),
        ("partners", "Partners"),
    ]

    def link(key, label):
        href = filename(key, lang) if key in ("speakers", "partners", "live-blog", "outcomes") else f"{home}#{key}"
        current = ' aria-current="page"' if href == filename(page, lang) else ""
        return f'<a href="{href}"{current}>{label}</a>'

    main_links = "".join(link(*item) for item in sections)
    all_sections = [
        ("invitation", t("Uitnodiging", "Invitation")), *sections[1:5],
        ("organising-team", t("Organisatieteam", "Organising team")),
        ("organisation-showcase", t("Organisaties in de praktijk", "Organisation showcase")),
        sections[6], ("workshop-takeaways", t("Terugblik", "Workshop takeaways")),
        sections[5], ("resources", t("Nieuws & downloads", "News & downloads")),
        ("live-blog", t("Liveblog", "Live Blog")), ("outcomes", t("Opbrengsten & vervolg", "Outcomes & follow-up")),
        ("registration", registration),
    ]
    all_links = "".join(link(*item) for item in all_sections)
    languages = []
    for language in ("nl", "en"):
        selected = ' class="on" aria-current="true"' if lang == language else ""
        languages.append(f'<a href="{filename(page, language)}" lang="{language}" hreflang="{language}"{selected}>{language.upper()}</a>')
    header = f'''<a class="skip" href="#main">{t("Naar de inhoud", "Skip to content")}</a>
    <header><div class="headwrap"><a class="identity" href="{home}" aria-label="Nyenrode – BenS 2027"><img src="assets/logo.svg" alt="Nyenrode Business Universiteit"></a>
    <div class="edition">{event_name(lang)}</div><nav class="desktop" aria-label="{t("Hoofdnavigatie","Main navigation")}">{main_links}</nav>
    <div class="lang" aria-label="{t("Taal","Language")}">{'<span>/</span>'.join(languages)}</div>
    <a class="navreg" href="{home}#registration">{registration}</a>
    <button class="menu" aria-label="Menu" aria-expanded="false" aria-controls="menupanel"><svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button></div>
    <nav class="quicknav" aria-label="{t("Snel naar","Quick links")}">{link(*sections[1])}{link(*sections[3])}{link(*sections[2])}</nav>
    <nav id="menupanel" aria-label="{t("Menu voor alle onderdelen", "All sections menu")}" hidden>{all_links}</nav></header>'''
    footer = f'''<footer><div class="wrap"><div class="footer-brand">{event_name(lang)}</div><nav aria-label="{t("Alle onderdelen","All sections")}">{all_links}</nav>
    <div class="credits"><span>Nyenrode Business Universiteit · Breukelen</span><a href="{filename("credits",lang)}">{t("Fotografie","Photography")}</a></div></div></footer>'''
    return header, footer

