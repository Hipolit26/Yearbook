from PIL import Image, ImageDraw

def ajouter_badge(image, type_delegue):
    
    image = image.convert("RGBA")

    badge_size = int(image.width * 0.15)
    badge = Image.new("RGBA", (badge_size, badge_size), (0,0,0,0))
    draw = ImageDraw.Draw(badge)

    if type_delegue == "1":
        draw.ellipse((0,0, badge_size, badge_size), fill=(0, 200, 0, 255))
    elif type_delegue == "2":
        draw.regular_polygon((badge_size // 2, badge_size // 2, badge_size // 2), n_sides = 5, fill =(255, 200, 0, 255))    

    x = image.width - badge_size - 5
    y = 5

    image.paste(badge, (x, y), badge)

    return image     


