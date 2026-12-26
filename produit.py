import api
import donnees

def ajouter_pays():
    nom = input("Nom du pays : ").strip()
    infos = api.chercher_pays(nom)
    if infos is None:
        return
    
    pays = donnees.charger_pays()
    for p in pays:
        if p["nom"].lower() == infos["nom"].lower():
            print("Ce pays existe deja.")
            return

    pays.append(infos)
    donnees.sauvegarder_pays(pays)
    print("Pays ajoute avec succes.")

def afficher_pays():
    pays = donnees.charger_pays()
    if len(pays) == 0:
        print("Aucun pays enregistre.")
        return

    for p in pays:
        print(p["nom"], "|", p["capitale"], "|", p["population"], "|", p["region"])


def rechercher_pays():
    nom = input("Rechercher un pays : ").strip().lower()
    pays = donnees.charger_pays()
    trouve = False

    for p in pays:
        if nom in p["nom"].lower():
            print(p["nom"], "|", p["capitale"], "|", p["population"], "|", p["region"])
            trouve = True

    if not trouve:
        print("Aucun resultat.")