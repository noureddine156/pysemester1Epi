
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Découper la phrase en mots
mots = phrase.split()

# Créer deux listes vides
liste_paire = []
liste_impaire = []

# Parcourir les mots
for mot in mots:
    if len(mot) % 2 == 0:
        liste_paire.append(mot)
    else:
        liste_impaire.append(mot)

# Afficher les deux listes
print("Mots de longueur paire :", liste_paire)
print("Mots de longueur impaire :", liste_impaire)
