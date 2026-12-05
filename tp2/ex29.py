
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Saisir les deux mots à rechercher
mot1 = input("Saisir le premier mot : ")
mot2 = input("Saisir le deuxième mot : ")

# Découper la phrase en mots
mots = phrase.split()

# Vérifier si les deux mots sont consécutifs
trouve = False

for i in range(len(mots) - 1):
    if mots[i] == mot1 and mots[i + 1] == mot2:
        trouve = True
        break

# Afficher le résultat
if trouve:
    print("Les deux mots apparaissent consécutivement.")
else:
    print("Les deux mots n'apparaissent pas consécutivement.")
