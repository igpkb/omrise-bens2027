"""Create the bilingual A4 downloads after generating the HTML programme."""
from io import BytesIO
from gathering import ATLAS_URL, BAE_PROJECT_URL, BAE_URL, LAUNCH_URLS
from gathering import WORKSHOP_CODES
from pathlib import Path

from bs4 import BeautifulSoup
from PIL import Image, ImageOps
from reportlab.graphics.barcode import qr
from reportlab.lib.colors import HexColor, Color, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

DIST = Path(__file__).resolve().parent / "dist"
W, H = A4
NAVY, INK, GOLD, IVORY = map(HexColor, ["#102e45","#354650","#9b7437","#f8f5ee"])
LEFT = 42
WIDTH = W - 2 * LEFT


def lines(text, font, size, width):
    result, current = [], ""
    for word in text.split():
        proposed = (current + " " + word).strip()
        if current and stringWidth(proposed, font, size) > width:
            result.append(current)
            current = word
        else:
            current = proposed
    return result + ([current] if current else [])


def paragraph(c, text, x, y, font, size, width, leading, colour=INK):
    c.setFont(font, size)
    c.setFillColor(colour)
    for line in lines(text, font, size, width):
        c.drawString(x, y, line)
        y -= leading
    return y


def contributor_names(card):
    credit = card.select_one(".workshop-credit")
    return credit.get_text(" ", strip=True).removeprefix(credit.span.get_text(strip=True)).strip()


def photo(c, slug, x, y, w, h):
    with Image.open(DIST / "assets" / f"workshop-{slug}.webp") as source:
        focus_y = 0.17 if slug == "breathing" else 0.42
        cropped = ImageOps.fit(source.convert("RGB"), (round(w * 2.4), round(h * 2.4)), centering=(0.5, focus_y))
        buf = BytesIO()
        cropped.save(buf, format="JPEG", quality=88)
        c.drawImage(ImageReader(BytesIO(buf.getvalue())), x, y, w, h)


def registration(c, url, nl):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, 116, stroke=0, fill=1)
    paragraph(c, "Aanmelden" if nl else "Registration", LEFT, 74, "Times-Bold", 23, 364, 25, white)
    message = ("Open het deelnameformulier of scan de QR-code." if nl else
               "Open the participation form or scan the QR code.")
    paragraph(c, message, LEFT, 51, "Helvetica", 10.8, 365, 13, white)
    label = "Open het deelnameformulier" if nl else "Open the participation form"
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(LEFT, 27, label)
    end = LEFT + stringWidth(label, "Helvetica-Bold", 10)
    c.setStrokeColor(white)
    c.line(LEFT, 24, end, 24)
    c.linkURL(url, (LEFT, 19, end+4, 41), relative=0)
    size = 91
    x, y = W-LEFT-size, 13
    c.setFillColor(white)
    c.rect(x, y, size, size, fill=1, stroke=0)
    code = qr.QrCodeWidget(url, barLevel="M", barWidth=size, barHeight=size, barBorder=4)
    from reportlab.graphics.shapes import Drawing
    from reportlab.graphics import renderPDF
    drawing = Drawing(size,size)
    drawing.add(code)
    renderPDF.draw(drawing,c,x,y)
    c.linkURL(url,(x,y,x+size,y+size),relative=0)


def generate():
    directory = DIST / "flyers"
    directory.mkdir(exist_ok=True)
    for lang, filename in [("nl","index.html"),("en","en.html")]:
        nl = lang == "nl"
        def t(dutch, english): return dutch if nl else english
        page = BeautifulSoup((DIST / filename).read_text(encoding="utf-8"),"html.parser")
        event = page.select_one(".edition").get_text(strip=True)
        theme = page.h1.get_text(" ",strip=True)
        url = page.select_one("#registration a.btn")["href"]
        cards = {c["id"].removeprefix("workshop-"):c for c in page.select("#workshops .workshop-card")}
        date = t("Zaterdag 20 maart 2027", "Saturday 20 March 2027")
        for slug in ["symposium",*cards]:
            full = slug == "symposium"
            card = None if full else cards[slug]
            title = theme if full else card.h3.get_text(" ",strip=True)
            c = canvas.Canvas(str(directory / f"{slug}-{lang}.pdf"), pagesize=A4, pageCompression=1)
            c.setTitle(title + " | " + event)
            c.setSubject(date + " | Nyenrode Business Universiteit, Breukelen")
            c.setFillColor(IVORY)
            c.rect(0,0,W,H,fill=1,stroke=0)
            c.setFillColor(NAVY)
            c.rect(0,H-61,W,61,fill=1,stroke=0)
            paragraph(c,"Nyenrode Business Universiteit",LEFT,H-35,"Times-Bold",16,276,18,white)
            c.setFillColor(white)
            c.setFont("Helvetica",10)
            c.drawRightString(W-LEFT,H-34,event)
            if full:
                paragraph(c,"SYMPOSIUM",LEFT,H-94,"Helvetica-Bold",10,WIDTH,12,GOLD)
            else:
                number, colour = WORKSHOP_CODES[slug]
                c.setFillColor(HexColor(colour))
                c.roundRect(LEFT,H-101,87,23,11,fill=1,stroke=0)
                paragraph(c,f"WORKSHOP {number}",LEFT+9,H-93,"Helvetica-Bold",10,75,12,white)
            y = paragraph(c,title,LEFT,H-138,"Times-Roman",38,WIDTH,40,NAVY)
            subtitle = page.select_one(".hero-content > p").get_text(" ",strip=True) if full else card.select_one(".sub").get_text(" ",strip=True)
            y = paragraph(c,subtitle,LEFT,y+9,"Times-Italic",16,WIDTH,19)
            img_h = 65 if full else 235
            bottom = y - 5 - img_h
            if full:
                gap = 3
                w = (WIDTH-(len(cards)-1)*gap)/len(cards)
                for i,key in enumerate(cards): photo(c,key,LEFT+i*(w+gap),bottom,w,img_h)
            else:
                photo(c,slug,LEFT,bottom,WIDTH,img_h)
            y=bottom-27
            y=paragraph(c,date+"   |   10.00–15.00",LEFT,y,"Helvetica-Bold",13,WIDTH,18,NAVY)
            y=paragraph(c,"Nyenrode Business Universiteit  ·  Straatweg 25, 3621 BG Breukelen",LEFT,y,"Helvetica",10,WIDTH,15)-8
            c.setStrokeColor(HexColor("#d4c9b7"));c.line(LEFT,y,W-LEFT,y);y-=24
            if full:
                y=paragraph(c,t("Ochtendplenair · Koetshuis","Morning plenary · Koetshuis (Coach House)"),LEFT,y,"Times-Bold",19,WIDTH,22,NAVY)
                for session in page.select(".morning-sessions .session"):
                    kind = session.select_one(".kind").get_text(strip=True)
                    title = session.h3.get_text(" ", strip=True)
                    if session.get("id") == "bae-panel":
                        title += " · Jos de Blok & Sharda Nandram"
                    y = paragraph(c, f"{kind} – {title}", LEFT, y, "Helvetica", 10.5, WIDTH, 13)
                    if session.get("id") == "dashboard-launch":
                        access = t("SiM, RuR, IST en II: één code via sim.omrise.net.", "SiM, RuR, IST and II: one code from sim.omrise.net.")
                        y = paragraph(c, access, LEFT + 14, y, "Helvetica", 10.5, WIDTH - 14, 15)
                y -= 8
                y=paragraph(c,t("Vijf parallelle workshops","Five parallel workshops"),LEFT,y,"Times-Bold",19,WIDTH,22,NAVY)
                for key, item in cards.items():
                    number, colour = WORKSHOP_CODES[key]
                    c.setFillColor(HexColor(colour))
                    c.circle(LEFT+6, y+4, 7, fill=1, stroke=0)
                    c.setFillColor(white)
                    c.setFont("Helvetica-Bold", 9)
                    c.drawCentredString(LEFT+6, y+1, str(number))
                    label = item.h3.get_text(" ", strip=True) + " – "
                    names = contributor_names(item)
                    if key == "bae":
                        x = LEFT + 20 + stringWidth(label, "Helvetica", 11.2)
                        c.linkURL(ATLAS_URL, (x, y-3, x+stringWidth(names, "Helvetica", 11.2), y+11))
                    y=paragraph(c,label+names,LEFT+20,y,"Helvetica",11.2,WIDTH-20,14)
                y=paragraph(c,t("Middagplenair · Koetshuis","Afternoon plenary · Koetshuis (Coach House)"),LEFT,y-4,"Times-Bold",17,WIDTH,20,NAVY)
                for session in page.select(".afternoon-sessions .session"):
                    kind=session.select_one(".kind").get_text(strip=True)
                    title=session.h3.get_text(" ",strip=True)
                    panellists=[a.get_text(" ",strip=True) for a in session.select("p a")]
                    if panellists:
                        title += " · " + ", ".join(panellists)
                    y=paragraph(c,f"{kind} - {title}",LEFT,y,"Helvetica",10.5,WIDTH,13)
                y=paragraph(c,t("Programmavoorzitter","Programme chair")+" · Prof. dr. Sharda Nandram",LEFT,y-5,"Helvetica-Bold",10.5,WIDTH,15,NAVY)
            else:
                description = card.select(".workshop-copy > p")[1]
                for anchor in description.select("a"): anchor.extract()
                y=paragraph(c,description.get_text(" ",strip=True),LEFT,y,"Times-Roman",16,WIDTH,21,NAVY)-7
                y=paragraph(c,t("Workshopbegeleiding","Workshop contributors"),LEFT,y,"Helvetica-Bold",10.5,WIDTH,15,GOLD)
                names = contributor_names(card)
                if slug == "bae":
                    c.linkURL(ATLAS_URL, (LEFT, y-3, LEFT+stringWidth(names, "Helvetica-Bold", 13), y+13))
                y=paragraph(c,names,LEFT,y,"Helvetica-Bold",13,WIDTH,17,NAVY)-7
                y=paragraph(c,t("Deze workshop is een van vijf gelijktijdige sessies. Geef bij het aanmelden aan welke workshop uw voorkeur heeft.","This is one of five concurrent sessions. Indicate your workshop preference when you register."),LEFT,y,"Helvetica",11,WIDTH,15)
            assert y >= 116, (slug,lang,y)
            registration(c,url,nl)
            if full or slug == "bae":
                x = LEFT
                c.setFillColor(white)
                link_size = 9 if full else 10
                c.setFont("Helvetica", link_size)
                urls = [BAE_URL, BAE_PROJECT_URL]
                if full:
                    urls.extend(LAUNCH_URLS)
                for project_url in urls:
                    domain = project_url.removeprefix("https://").rstrip("/") if full else project_url
                    width = stringWidth(domain, "Helvetica", link_size)
                    c.drawString(x, 98, domain)
                    c.line(x, 96, x + width, 96)
                    c.linkURL(project_url, (x, 94, x + width, 109), relative=0)
                    x += width + 7
            c.showPage()
            c.save()

if __name__ == "__main__":
    generate()
