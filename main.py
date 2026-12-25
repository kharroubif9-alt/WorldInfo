import produit


def main():

    while True:

        print("\n===== COUNTRY EXPLORER =====")
        print("1. Ajouter un pays")
        print("2. Afficher les pays")
        print("3. Rechercher un pays")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            produit.ajouter_pays()

        elif choix == "2":
            produit.afficher_pays()

        elif choix == "3":
            produit.rechercher_pays()

        elif choix == "4":
            print("Au revoir !")
            break

        else:
            print("Choix invalide.")


if _name_ == "_main_":
    main()