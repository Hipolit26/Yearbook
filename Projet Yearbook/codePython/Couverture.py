from PIL import Image, ImageDraw, ImageFont
from pageBlanche import tramePageBlanche


def textLogoCouverture(orientation = "portrait"):
    page = tramePageBlanche(orientation)[0]
    draw1 = ImageDraw.Draw(page)
    page_width, page_height = page.size
    
    try:
        font = ImageFont.truetype("arial.ttf", 50)
    except:
        font = ImageFont.load_default()

    text = "BACHELOR 1ER ANNEE 2025-2026"
    text_width = draw1.textlength(text, font = font)
    x_text = (page_width - text_width) //2
    y_text = int(page_height * 0.3)

    draw1.text((x_text, y_text), text, font=font, fill= "black")

    page.save("couverture.pdf")

textLogoCouverture()