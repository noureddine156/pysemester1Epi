
# Saisir un paragraphe
paragraphe = input("Saisir un paragraphe : ")

# Initialiser le compteur
compteur = 0

# Parcourir chaque caractère du paragraphe
for caractere in paragraphe:
    if caractere == "." or caractere == "!" or caractere == "?":
        compteur += 1

# Afficher le résultat
print("Le nombre de phrases est :", compteur)
