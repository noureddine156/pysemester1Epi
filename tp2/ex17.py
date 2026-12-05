phrase = input("Saisir une phrase : ")

mots = phrase.split()

for mot in mots:
    if len(mot) >= 5:
        print(mot)