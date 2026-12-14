"""Build the five A4 research platform flyers in Dutch and English."""
import json
from pathlib import Path

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

from flyers import paragraph
from gathering import SIM_URL, RUR_URL, II_URL, IST_URL, BAE_URL

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
MEDIA = ROOT / "platform-media"
URLS = {"sim": SIM_URL, "rur": RUR_URL, "ii": II_URL, "ist": IST_URL, "bae": BAE_URL}
INK = HexColor("#173247")
MUTED = HexColor("#4F6063")
PAPER = HexColor("#FFFDFA")
RULE = HexColor("#D6DAD6")
W, H = A4
M = 37
WIDTH = W - M * 2


def fit_image(pdf, path, x, y, w, h):
    image = ImageReader(str(path))
    iw, ih = image.getSize()
    scale = min(w / iw, h / ih)
    pdf.drawImage(image, x + (w - iw * scale) / 2, y + (h - ih * scale) / 2,
                  iw * scale, ih * scale, mask="auto")


def qr_link(pdf, url, x, y, size):
    symbol = QrCodeWidget(url, barLevel="M", barBorder=4, barWidth=size, barHeight=size)
    drawing = Drawing(size, size)
    drawing.add(symbol)
    pdf.setFillColor(white)
    pdf.rect(x, y, size, size, stroke=0, fill=1)
    renderPDF.draw(drawing, pdf, x, y)
    pdf.linkURL(url, (x, y, x + size, y + size), thickness=0)


def make_flyer(key, item, lang):
    url = URLS[key]
    nl = lang == "nl"
    copy = item[lang]
    accent = HexColor(item["accent"])
    out = DIST / "flyers" / f"platform-{key}-{lang}.pdf"
    out.parent.mkdir(exist_ok=True)
    pdf = Canvas(str(out), pagesize=A4, pageCompression=1)
    pdf.setTitle(item["title"] + " | Business & Spirituality 2027 | " + lang.upper())
    pdf.setAuthor("Business & Spirituality Symposium 2027")
    pdf.setFillColor(PAPER)
    pdf.rect(0, 0, W, H, stroke=0, fill=1)
    pdf.setFillColor(accent)
    pdf.rect(M, H - 38, 30, 3, stroke=0, fill=1)
    paragraph(pdf, "NYENRODE   /   BUSINESS & SPIRITUALITY 2027", M + 40, H - 40, "Helvetica-Bold", 9, 350, 12, INK)
    pdf.setFont("Helvetica", 9)
    pdf.drawRightString(W - M, H - 40, "20 MAART 2027" if nl else "20 MARCH 2027")
    end_title = paragraph(pdf, item["title"], M, H - 90, "Times-Roman", 32, WIDTH, 34, INK)
    paragraph(pdf, copy["lead"], M, end_title + 9, "Helvetica", 13, WIDTH, 17, MUTED)

    # Images are from the platform's access page, atlas or figure collection.
    visual_y, visual_h = 463, 210
    pdf.setFillColor(HexColor("#F0F1EB"))
    pdf.roundRect(M, visual_y, WIDTH, visual_h, 6, stroke=0, fill=1)
    if key == "sim":
        fit_image(pdf, MEDIA / "sim.png", M + 8, visual_y + 7, WIDTH - 16, visual_h - 14)
    elif key == "bae":
        fit_image(pdf, MEDIA / "bae-scene.jpg", M + 10, visual_y + 12, 336, visual_h - 24)
        fit_image(pdf, MEDIA / f"bae-{lang}.png", M + 354, visual_y + 7, WIDTH - 370, visual_h - 14)
    else:
        fit_image(pdf, MEDIA / f"{key}.png", M + 8, visual_y + 6, WIDTH * .57, visual_h - 12)
        fit_image(pdf, DIST / "assets/platforms" / f"{key}.webp", M + WIDTH * .60, visual_y + 10, WIDTH * .36, visual_h - 20)
    paragraph(pdf, copy["caption"], M, visual_y - 13, "Helvetica-Oblique", 8.5, WIDTH, 11, MUTED)
    paragraph(pdf, "Wat kun je ermee?" if nl else "What can you do here?", M, 406, "Times-Roman", 21, WIDTH, 24, INK)
    y = 382
    for heading, body in copy["features"]:
        pdf.setStrokeColor(RULE)
        pdf.line(M, y + 7, W - M, y + 7)
        left = paragraph(pdf, heading, M, y - 10, "Helvetica-Bold", 11.5, 146, 14, accent)
        right = paragraph(pdf, body, M + 160, y - 10, "Helvetica", 11, WIDTH - 160, 14, INK)
        y = min(left, right) - 10
    if y < 154:
        raise ValueError(f"Feature copy overlaps the download panel: {key}/{lang}")

    pdf.setFillColor(INK)
    pdf.roundRect(M, 39, WIDTH, 112, 6, fill=1, stroke=0)
    paragraph(pdf, "Probeer het platform" if nl else "Explore the platform",
              M + 15, 127, "Helvetica-Bold", 13, 355, 15, white)
    paragraph(pdf, copy["start"], M + 15, 106, "Helvetica", 11, WIDTH - 135, 14, white)
    domain = url.removeprefix("https://")
    paragraph(pdf, domain, M + 15, 58, "Helvetica-Bold", 13, 270, 15, white)
    pdf.linkURL(url, (M + 12, 51, M + 20 + pdf.stringWidth(domain, "Helvetica-Bold", 13), 72), thickness=0)
    qr_link(pdf, url, W - M - 92, 55, 79)
    if key != "bae":
        access = "Gedeelde toegangscode aanvragen via sim.omrise.net" if nl else "Request the shared access code at sim.omrise.net"
        paragraph(pdf, access, M, 21, "Helvetica", 9, WIDTH, 11, MUTED)
        pdf.linkURL(SIM_URL, (M, 17, M + pdf.stringWidth(access, "Helvetica", 9), 31), thickness=0)
    pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    catalogue = json.loads((ROOT / "platform-flyers.json").read_text(encoding="utf-8"))
    for key, item in catalogue.items():
        for lang in ("nl", "en"):
            make_flyer(key, item, lang)

