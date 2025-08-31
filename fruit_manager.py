import json

def ouvrir_inventaire(inventaire):
    with open(inventaire, 'r', encoding="utf-8") as fichier:
        inventaire = json.load(fichier)
        return inventaire

def ecrire_invetaire(inventaire):
    with open(inventaire, 'w', encoding="utf-8") as fichier:
        inventaire = json.dump(inventaire, fichier, indent=4, ensure_ascii=False)

def afficher_inventaire(inventaire):
    print("Inventaire actuel :")
    for fruit, quantite in inventaire.items():
        print(f"{fruit.capitalize()} : {quantite} unités")
        
def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n✅ Récolté {quantite} unités de {fruit}.")
    
def vendre(inventaire, fruit, quantite):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        print(f"\nVendu {quantite} unités de {fruit}.")
    else:
        print(f"\n❌ pas asser de {fruit} pour vendre {quantite} unités.")
        
if __name__ == "__main__":
    afficher_inventaire(inventaire)
    recolter(inventaire, "bananes", 10)
    vendre(inventaire, "bananes", 5)
    afficher_inventaire(inventaire)
    
