import random

def jouer():
    nombre_mystere = random.randint(1, 100)
    tentatives = 0
    trouve = False

    print("=== BIENVENUE AU JUSTE PRIX ===")
    print("J'ai choisi un nombre entre 1 et 100. À vous de le deviner !")

    while not trouve:
        saisie = input("\nProposez un nombre : ").strip()

        try:
            proposition = int(saisie)
        except ValueError:
            print("Erreur : Veuillez entrer un nombre entier valide.")
            continue

        tentatives += 1

        if proposition < 1 or proposition > 100:
            print("Le nombre doit être compris entre 1 et 100 !")
            continue

        if proposition < nombre_mystere:
            print("C'est plus grand !")
        elif proposition > nombre_mystere:
            print("C'est plus petit !")
        else:
            trouve = True
            print(f"\nFélicitations ! Vous avez trouvé le Juste Prix ({nombre_mystere}) en {tentatives} tentatives !")

if __name__ == "__main__":
    jouer()
