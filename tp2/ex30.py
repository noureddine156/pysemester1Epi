
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Saisir le mot à rechercher
mot = input("Saisir le mot à rechercher : ")

# Découper la phrase en une liste de mots
mots = phrase.split()

# Rechercher toutes les positions du mot
positions = []

for i in range(len(mots)):
    if mots[i] == mot:
        positions.append(i)

# Afficher le résultat
if len(positions) > 0:
    print("Le mot apparaît aux positions :", positions)
else:
    print("Le mot n'existe pas dans la phrase.")
