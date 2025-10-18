import random
import time

def jeu_prediction():
    print("🎯 Bienvenue au jeu de prédiction de nombres !")
    print("Choisissez un niveau de difficulté :")
    print("1. Facile (1-10)\n2. Moyen (1-50)\n3. Difficile (1-100)")

    niveau = int(input("Votre choix (1/2/3) : "))
    bornes = {1: 10, 2: 50, 3: 100}
    limite = bornes.get(niveau, 10)
    nombre_secret = random.randint(1, limite)
    essais = 0
    debut = time.time()

    while True:
        try:
            prediction = int(input(f"Devinez un nombre entre 1 et {limite} : "))
            essais += 1
            if prediction < nombre_secret:
                print("Trop petit ! 🔽")
            elif prediction > nombre_secret:
                print("Trop grand ! 🔼")
            else:
                duree = round(time.time() - debut, 2)
                print(f"Bravo 🎉! Vous avez trouvé en {essais} essais et {duree}s.")
                break
        except ValueError:
            print("Veuillez entrer un nombre valide !")

if __name__ == "__main__":
    jeu_prediction()
