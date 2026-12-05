phrase = input("Entrez une phrase : ")

mots = phrase.split()

for mot in mots:
    print(mot)

print("Nombre total de mots :", len(mots))
