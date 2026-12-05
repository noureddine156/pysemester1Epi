phrase = input("Entrez une phrase : ")

mots = phrase.split()

voyelles = "aeiouAEIOU"
compteur = 0

for mot in mots:
    if mot[0] in voyelles:
        compteur = compteur + 1

print("Nombre de mots qui commencent par une voyelle :", compteur)