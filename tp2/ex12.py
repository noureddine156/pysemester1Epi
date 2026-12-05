phrase = input("Entrez une phrase : ")

mots = phrase.split()

longueur_max = 0
mots_plus_longs = []

for mot in mots:
    longueur = len(mot)

    if longueur > longueur_max:
        longueur_max = longueur
        mots_plus_longs = [mot]

    elif longueur == longueur_max:
        mots_plus_longs.append(mot)

print("Mot(s) le(s) plus long(s) :")

for mot in mots_plus_longs:
    print(mot)

print("Longueur :", longueur_max)