
import string

# Saisir une phrase
phrase = input("Saisir une phrase : ")

# Convertir en minuscules
phrase = phrase.lower()

# Supprimer la ponctuation simple
for caractere in string.punctuation:
    phrase = phrase.replace(caractere, "")

# Découper la phrase en mots
mots = phrase.split()

# Compter la fréquence de chaque mot
frequences = {}

for mot in mots:
    if mot in frequences:
        frequences[mot] += 1
    else:
        frequences[mot] = 1

# Trier les mots par fréquence décroissante
mots_tries = sorted(frequences.items(),
                    key=lambda element: element[1],
                    reverse=True)

# Afficher les trois mots les plus fréquents
print("Les trois mots les plus fréquents :")

for mot, frequence in mots_tries[:3]:
    print(mot, ":", frequence)
