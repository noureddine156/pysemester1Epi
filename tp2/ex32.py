
# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Découper la phrase en mots
mots = phrase.split()

# Parcourir les mots
for mot in mots:
    if mot[0].lower() == mot[-1].lower():
        print(mot)
