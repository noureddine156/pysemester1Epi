phrase = input("Saisir une phrase : ")

mots = phrase.split()

mots_uniques = []

for mot in mots:
    if mot not in mots_uniques:
        mots_uniques.append(mot)

nouvelle_phrase = " ".join(mots_uniques)

print("Phrase sans répétition :", nouvelle_phrase)