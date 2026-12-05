phrase = input("Entrez une phrase : ")

mots = phrase.lower().split()

frequences = {}

for mot in mots:
    if mot in frequences:
        frequences[mot] = frequences[mot] + 1
    else:
        frequences[mot] = 1

for mot in frequences:
    print(mot, ":", frequences[mot])