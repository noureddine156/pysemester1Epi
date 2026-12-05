
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Découper la phrase en mots
mots = phrase.split()

# Calculer la longueur totale des mots
total = 0
for mot in mots:
    total += len(mot)

# Calculer la longueur moyenne
moyenne = total / len(mots)

print("La longueur moyenne est :", moyenne)

# Afficher les mots plus longs que la moyenne
print("Les mots dont la longueur est supérieure à la moyenne :")

for mot in mots:
    if len(mot) > moyenne:
        print(mot)
