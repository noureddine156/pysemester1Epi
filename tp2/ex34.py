
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Découper la phrase en mots
mots = phrase.split()

# Créer un dictionnaire vide
dictionnaire = {}

# Parcourir les mots
for mot in mots:
    longueur = len(mot)

    if longueur in dictionnaire:
        dictionnaire[longueur].append(mot)
    else:
        dictionnaire[longueur] = [mot]

# Afficher le dictionnaire
print(dictionnaire)
