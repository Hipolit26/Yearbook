from pageEleves import pageEleves
from PageGarde import pageGarde
from Couverture import textLogoCouverture
def preferencesUtilisateur():
    
    while True:
        orientation = input("choisir l'orientation (portrait/paysage): ").strip().lower()
        if orientation == "":
            orientation = "portrait"
        if orientation in ["portrait", "paysage"]:
            break
        print("Réponse invalide. Tape 'portrait' ou 'paysage'.")

    while True:
        afficher_citation = input("afficher les citations (oui/non): ").strip().lower() 
        if afficher_citation == "":
            afficher_citation = "oui"
        if afficher_citation in ["oui", "non"]:
            afficher_citation = (afficher_citation == "oui")
            break
        print("Réponse invalide. Tape 'oui' ou 'non'.")

    while True:
        noir_blanc = input("Photos en noir et blanc (oui/non): ").strip().lower()
        if noir_blanc == "":
            noir_blanc = "non"
        if noir_blanc in ["oui", "non"]:
            noir_blanc = (noir_blanc == "oui")
            break
        print("Réponse invalide. Tape 'oui' ou 'non'.")
        
    return orientation, afficher_citation, noir_blanc

if __name__ == "__main__":
    orientation, afficher_citation, noir_blanc = preferencesUtilisateur()
    print(f"Préferences : orientation = {orientation}, afficher_citation = {afficher_citation}, noir_blanc = {noir_blanc}")
    print("génération de la couverture")
    textLogoCouverture(orientation)
    print("Génération de la page de garde")
    pageGarde(orientation)
    print("Génération de l'album en cours")
    pageEleves(orientation, afficher_citation, noir_blanc)
    print("Terminé, page généré.")
