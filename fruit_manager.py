import json
import datetime
import os

def ouvrir_prix(path="data/prix.json"):
    with open(path, 'r', encoding="utf-8") as fichier:
        prix = json.load(fichier)
    return prix

def ouvrir_inventaire(path="data/inventaire.json"):
    with open(path, 'r', encoding="utf-8") as fichier:
        inventaire = json.load(fichier)
    return inventaire

def ecrire_inventaire(inventaire, path="data/inventaire.json"):
    with open(path, 'w', encoding="utf-8") as fichier:
        json.dump(inventaire, fichier, indent=4, ensure_ascii=False)

def enregistrer_tresorerie_historique(tresorerie, path="data/tresorerie_history.json"):
    historique = []
    if os.path.exists(path):
        with open(path, 'r', encoding="utf-8") as f:
            try:
                historique = json.load(f)
            except:
                historique = []
    historique.append({"timestamp":datetime.now().isoformat(), "tresorerie": tresorerie})
    with open(path, 'w', encoding="utf-8") as f:
        json.dump(historique, f, indent=4, ensure_ascii=False)

def lire_tresorerie_historique(path="data/tresorerie_history.json"):
    if os.path.exists(path):
        with open(path, 'r', encoding="utf-8") as f:
            try:
                historique = json.load(f)
                return historique
            except:
                return []
    return []     
    
def ouvrir_tresorerie(path="data/tresorerie.txt"):
    with open(path, 'r', encoding="utf-8") as fichier:
        tresorerie = json.load(fichier)
    return tresorerie

def ecrire_tresorerie(tresorerie, path="data/tresorerie.txt"):
    with open(path, 'w', encoding="utf-8") as fichier:
        json.dump(tresorerie, fichier, indent=4, ensure_ascii=False)    

def afficher_tresorerie(tresorerie):
    print(f"\n💰 Tresorerie actuelle : {tresorerie['tresorerie']} €")

def afficher_inventaire(inventaire):
    print("Inventaire actuel :")
    for fruit, quantite in inventaire.items():
        print(f"{fruit.capitalize()} : {quantite} unités")
        
def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n✅ Récolté {quantite} unités de {fruit}.")
    
def vendre(inventaire, fruit, quantite, tresorerie, prix):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        tresorerie['tresorerie'] += prix.get(fruit, 0) * quantite
        enregistrer_tresorerie_historique(tresorerie)
        print(f"\nVendu {quantite} unités de {fruit}.")
        return (inventaire, tresorerie)
    else:
        print(f"\n❌ pas asser de {fruit} pour vendre {quantite} unités.")
        
if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix = ouvrir_prix()
    
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    
    recolter(inventaire, "bananes", 10)
    inventaire, tresorerie = vendre(inventaire, "bananes", 5, tresorerie, prix)
    
    ecrire_tresorerie(tresorerie)
    ecrire_inventaire(inventaire)
    
    afficher_inventaire(inventaire)
    afficher_tresorerie(tresorerie)
    
    
