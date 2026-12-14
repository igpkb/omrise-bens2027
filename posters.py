"""Generate press-ready vector posters and their web previews from the research catalogue."""
import json
from pathlib import Path

import fitz
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A0, A3, A4, landscape
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist/assets/research-posters"


def poster(path, item, topic, lang, size, accent):
    nl = lang == "nl"
    column = 0 if nl else 1
    portrait = size[1] > size[0]
    w, h = (530, 750) if portrait else (840, 594)
    pdf = Canvas(str(path), pagesize=size, pageCompression=1)
    pdf.setTitle(item["title"])
    pdf.setAuthor("Business & Spirituality Symposium 2027")
    pdf.setSubject(topic[0][column])
    pdf.scale(size[0] / w, size[1] / h)
    ink, pale, cream = "#122f43", "#dde9e5", "#fcfaf4"
    pad = 32
    pdf.setFillColor(HexColor(cream))
    pdf.rect(0, 0, w, h, fill=1, stroke=0)

    def paragraph(value, x, top, width, font, pt, leading, color=ink):
        lines = simpleSplit(value, font, pt, width)
        pdf.setFont(font, pt)
        pdf.setFillColor(HexColor(color))
        for i, line in enumerate(lines):
            pdf.drawString(x, top - i * leading, line)
        return top - len(lines) * leading

    half = (w - 3 * pad) / 2
    title_width = w - 2 * pad
    y = h - 30
    paragraph("NYENRODE   /   BUSINESS & SPIRITUALITY 2027", pad, y, title_width, "Helvetica-Bold", 10, 14)
    pdf.setStrokeColor(HexColor(accent))
    pdf.setLineWidth(2)
    pdf.line(pad, y - 13, w - pad, y - 13)
    y = paragraph(topic[0][column], pad, y - 48, title_width, "Helvetica-Bold", 16, 18, accent)
    y = paragraph(item["title"], pad, y - 14, title_width, "Times-Roman", 32 if portrait else 35, 37 if portrait else 39)
    y = paragraph(item["authors"], pad, y - 6, title_width, "Helvetica-Bold", 12, 16)
    if "journal" in item:
        y = paragraph(item["journal"] + "  /  " + item["year"], pad, y - 2, title_width, "Helvetica-Oblique", 11, 14)
    body_top = y - 26
    labels = ("Het onderzoek", "Wat het laat zien", "Vraag voor het symposium") if nl else ("The research", "What it shows", "Symposium question")
    width = title_width if portrait else half
    y = paragraph(labels[0], pad, body_top, width, "Helvetica-Bold", 12, 16, accent)
    y = paragraph(item[lang], pad, y - 4, width, "Times-Roman", 17, 21)
    x = pad if portrait else 2 * pad + half
    y2 = paragraph(labels[1], x, y - 13 if portrait else body_top, width, "Helvetica-Bold", 12, 16, accent)
    y2 = paragraph(topic[1][column], x, y2 - 4, width, "Times-Roman", 17, 21)
    panel_top = min(y, y2) - 10
    qwidth = title_width - 32
    question = topic[2][column]
    panel_height = 48 + 24 * len(simpleSplit(question, "Times-Italic", 20, qwidth))
    if panel_top - panel_height < 64:
        raise ValueError(f"Poster overflow: {path.name}")
    pdf.setFillColor(HexColor(pale))
    pdf.roundRect(pad, panel_top - panel_height, title_width, panel_height, 6, stroke=0, fill=1)
    paragraph(labels[2], pad + 16, panel_top - 19, qwidth, "Helvetica-Bold", 11, 14, accent)
    paragraph(question, pad + 16, panel_top - 46, qwidth, "Times-Italic", 20, 24)
    url = item.get("publication") or item["url"]
    footer_label = "Lees de oorspronkelijke publicatie" if nl else "Read the original publication"
    paragraph(footer_label, pad, 33, title_width - 65, "Helvetica-Bold", 12, 15, accent)
    paragraph("Nyenrode  /  20 maart 2027" if nl else "Nyenrode  /  20 March 2027", pad, 16, title_width, "Helvetica", 9, 12)
    qr = QrCodeWidget(url)
    size_qr = 52
    x1, y1, x2, y2 = qr.getBounds()
    draw = Drawing(size_qr, size_qr, transform=[size_qr/(x2-x1), 0, 0, size_qr/(y2-y1), 0, 0])
    draw.add(qr)
    renderPDF.draw(draw, pdf, w - pad - size_qr, 4)
    pdf.linkURL(url, (pad, 22, w - pad, 54), relative=1, thickness=0)
    pdf.showPage()
    pdf.save()


def generate():
    def read(filename):
        return json.loads((ROOT / filename).read_text("utf-8"))
    topics = read("poster_topics.json")
    items = read("research-posters.json") + read("research-articles.json")
    for i, item in enumerate(items):
        for lang in ("nl", "en"):
            directory = OUT / lang
            directory.mkdir(parents=True, exist_ok=True)
            slug = item["slug"]
            for suffix, size in (("web", landscape(A4)), ("a0", landscape(A0)), ("a3", A3)):
                path = directory / f"{slug}-{suffix}.pdf"
                poster(path, item, topics[slug], lang, size, ["#20625a", "#845422", "#495c83"][i % 3])
                if suffix == "web":
                    with fitz.open(path) as doc:
                        doc[0].get_pixmap(matrix=fitz.Matrix(.80, .80)).save(directory / f"{slug}.jpg")


if __name__ == "__main__":
    generate()

