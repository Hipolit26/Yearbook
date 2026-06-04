import os

def recupCitation(citations_folder):
    
    Citations = {}

    for CitationEleves in os.listdir("data/data/citations"):
        if CitationEleves.lower().endswith(".txt"):
            id_image = os.path.splitext(CitationEleves)[0]
            chemin = os.path.join(citations_folder, CitationEleves)
            try:
                with open(chemin, "r", encoding = "utf-8") as f:
                    citation = f.read().strip()
                    if citation:
                        Citations[id_image] = citation
            except Exception as e : 
                print(f"[erreur] lecture {CitationEleves} : {e}")

    return Citations            
    
