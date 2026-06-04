from PIL import Image
from pageBlanche import tramePageBlanche

def pageGarde(orientation = "portrait"):
    page, page_width, page_height, _, _ = tramePageBlanche(orientation)
    image_path = "data/data/photoClasse.png"
    image = Image.open(image_path)
    if orientation == "portrait":
        image.thumbnail((page_width, int(page_height * 0.6)))
    else:
        image.thumbnail((page_width, int(page_height * 0.8)))    
    image_width, image_height = image.size
    page_width = page.width
    page_height = page.height
    left = (page_width - image_width) // 2
    top = (page_height - image_height) // 2

    page.paste(image, (left,top))

    page.save("pagegarde.pdf")

pageGarde()