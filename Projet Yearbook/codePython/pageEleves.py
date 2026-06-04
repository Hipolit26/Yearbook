from PIL import Image, ImageDraw, ImageFont
import csv
import os
from grillePage import grillePage
from pageBlanche import tramePageBlanche
from citations import recupCitation
from badge import ajouter_badge


def pageEleves(orientation= "portrait", afficher_citation = False , noir_blanc= False):
    print("DEBUG -> orientation:", orientation, "| citation:", afficher_citation, "| NB:", noir_blanc)
    base_page, page_width, page_height, overlay, orientation = tramePageBlanche(orientation)
    dossierimages = "data/data/images"
    
    if afficher_citation:
        if orientation == "portrait":
            cols = 3
            rows = 3
        else:
            cols = 5
            rows = 2
    else: 
        if orientation == "portrait":
            cols = 3
            rows = 5
        else:
            cols = 5
            rows = 3

    totalCases = cols * rows

    gap_width = max(100, int(page_width * 0.02))
    gap_height = max(80, int(page_height * 0.02))

        
    max_case_w = page_width - (cols + 1) * gap_width
    max_case_h = page_height - (rows + 1) * gap_height
    case_width = max_case_w // cols
    case_height = max_case_h // rows   

    if orientation == "portrait" and not afficher_citation:
        case_width = 200
        case_height = 250

    total_width = cols * case_width + (cols - 1)* gap_width
    total_height = rows * case_height + (rows - 1)* gap_height

    
    start_x = (page_width - (cols * case_width + (cols - 1)* gap_width)) //2
    start_y = (page_height - (rows * case_height + (rows - 1)* gap_height)) //2

     
    citations = {}
    if afficher_citation:
        citations = recupCitation("data/data/citations")

    csv_file = "data/data/promotion.csv"
    elevesId = {}
    delegue = {}
    if os.path.exists(csv_file):
        with open(csv_file, newline='', encoding = "utf-8-sig") as f:
            reader = csv.DictReader(f, delimiter = ";")
            for row in reader:
                id_image = row['ID'].strip()
                nom_prenom = f"{row['Prénom']} {row['Nom']}"
                elevesId[id_image] = nom_prenom  
                delegue[id_image] = row.get("Délégué", "").strip()
    else: 
        print("CSV introuvable")


    fichierImage = [f for f in os.listdir(dossierimages) if f.lower().endswith(".jpeg")]
    fichierImage.sort()
    pages = []
    page = None
    current_index = 0

    total_images = len(fichierImage)
    processed = 0
    page_count = 0

    for idx, filename in enumerate(fichierImage):
        processed +=1
        print(f"traitement image {processed}/{total_images} : {filename}")
        
        if current_index == 0:
            page = base_page.copy()
            page_count += 1
            print(f"Création de la page {page_count}")

        image_path = os.path.join(dossierimages, filename)
        id_image = os.path.splitext(filename)[0]

        try:
           image = Image.open(image_path).convert("RGBA")

        except Exception as e:
             print(f"erreur {filename} : {e}")
             continue
        

        if noir_blanc:
            try:
                image = image.convert("L").convert("RGBA")
            except: 
                image = image.convert("RGBA")

    

        try:
            if orientation == "portrait" and not afficher_citation:
                w, h = image.size
                target_ratio = case_width / case_height
                image_ratio = w /h

                if image_ratio > target_ratio:
                    new_w = int(h*target_ratio)
                    left = (w - new_w) //2
                    image = image.crop((left, 0, left + new_w, h))
                else:
                    new_h = int(w / target_ratio)
                    top = (h - new_h) //2
                    image = image.crop((0, top, w, top + new_h))

                image = image.resize((case_width, case_height), Image.LANCZOS)    

            else:
                image_copy = image.copy()
                image_copy.thumbnail((case_width, case_height),Image.LANCZOS)
                image = image_copy

        except: 
            print(f" impossible de redimensionner {filename}, saut de l'image.")
            continue
        
        col = current_index % cols
        row = current_index // cols
        x = start_x + col * (case_width + gap_width)
        y = start_y + row * (case_height + gap_height)
        try:
            if id_image in delegue and delegue[id_image] in ["1", "2"]:
                image = ajouter_badge(image, delegue[id_image]) 
            if image.mode in ("RGBA", "LA") or (hasattr(image, "getbands") and "A" in image.getbands()):
                page.paste(image,(x,y), image)   
            else:
                page.paste(image,(x,y))
        except Exception as e:
            try:
                page.paste(image.convert("RGB"), (x, y))
            except Exception as e2:
                print(f"erreur paste pour {filename}: {e} / {e2}")

                

        draw = ImageDraw.Draw(page)
        nom = elevesId.get(id_image, "nom inconnu")
        

        font_size = 20
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()


        bbox = draw.textbbox((0,0), nom, font=font)
        text_width = bbox[2] - bbox[0]
        text_x = x + (case_width - text_width) // 2
        photo_bottom = y + image.height
        text_y = photo_bottom + 5
        draw.text((text_x, text_y), nom, fill= "black", font = font)

        citation_text = citations.get(id_image, "")
        if citation_text:
            max_width = case_width - 10
            font_citation_size = 14
            min_font = 14

            def deuxLignes(text, draw_ctx, font, max_width):
                words = text.split()
                lines = ["", "", ""]
                current_line = 0
            
                for word in words:
                    test = (lines[current_line] + " " + word).strip()
                    bbox_test = draw_ctx.textbbox((0,0), test, font = font)
                    w_test = bbox_test[2] - bbox_test[0]

                    if w_test <= max_width:
                        lines[current_line] = test
                    else:
                        current_line += 1
                        if current_line >=3:
                            lines[2] = (lines[2] + " " + word).strip()
                            current_line = 2
                        else:
                            lines[current_line] = word

                return [line for line in lines if line.strip()]

            current_size = font_citation_size
            while current_size >= min_font:
                try:
                    font_citation = ImageFont.truetype("arial.ttf", current_size)
                except:
                    font_citation = ImageFont.load_default()
                
                lines_to_draw = deuxLignes(citation_text, draw, font_citation, max_width)
                ok = True
                
                for line in lines_to_draw:
                    bbox_line = draw.textbbox((0,0), line, font=font_citation)
                    if bbox_line[2] - bbox_line[0] > max_width:
                        ok = False
                        break
                if ok:
                    break               
                current_size -= 1
               
                 
            base_y = text_y + font_size + 5

            for j, line in enumerate(lines_to_draw):
                bbox_line = draw.textbbox((0,0), line, font = font_citation)
                line_width = bbox_line[2] - bbox_line[0]
                line_x = x + (case_width - line_width) //2
                line_y = base_y + j * (font_citation_size + 2)
                draw.text((line_x, line_y), line, fill="black", font = font_citation)
            

        current_index += 1

        if current_index == totalCases:
            pages.append(page)
            current_index = 0

    if current_index > 0 and page is not None:
        pages.append(page)

    if pages:
        pages[0].save("pageEleves.pdf", save_all=True, append_images=pages[1:])


    





