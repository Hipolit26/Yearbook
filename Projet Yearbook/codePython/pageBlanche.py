from PIL import Image

def tramePageBlanche(orientation="portrait"):
    
    if orientation =="paysage":
        page_width = 1754
        page_height = 1240
    else:    
        page_width = 1240
        page_height = 1754

    page = Image.new("RGBA",(page_width, page_height), "#c4b4f6")
    hautPage = Image.new("RGBA",(page_width,50), "#3d2683")
    piedPage = Image.new("RGBA",(page_width,50), "#3d2683")
    page.paste(hautPage,(0,0))
    page.paste(piedPage,(0, page_height - 50))
    overlay = Image.open("ressources/ressources/SUPINFO_LOGO_BLANC.png").convert("RGBA")
    overlay = overlay.copy()
    scale = 0.5
    new_width = int(overlay.width * scale)
    new_height = int(overlay.height * scale)
    overlay = overlay.resize((new_width, new_height), Image.LANCZOS)
    overlay.putalpha(50)
    x = (page_width - overlay.width) //2
    y = (page_height - overlay.height) //2
    page.paste(overlay, (x,y), overlay)
    #page.save("pageBlanche.pdf")  ligne de test 
    return page, page_width, page_height, overlay, orientation

tramePageBlanche()
    
