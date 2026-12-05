phrase = input("Saisir une phrase : ")

mots = phrase.split()

mots.sort(key=len)

print("Mots triés par longueur :")
print(" ".join(mots))