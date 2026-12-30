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
        print(p["nom"], "|", p["capitale"], "|", p["population"], "|", p["region"], "|", p["langues"], "|", p["devises"])


def rechercher_pays():
    nom = input("Rechercher un pays : ").strip()
    infos = api.chercher_pays(nom)

    if infos is None:

        print("Aucun resultat.")
        return


    print("\n--- Informations du pays ---")
    print("Nom :", infos["nom"])
    print("Capitale :", infos["capitale"])
    print("Population :", infos["population"])
    print("Region :", infos["region"])
    print("Langues :", infos["langues"])
    print("Devises :", infos["devises"])
