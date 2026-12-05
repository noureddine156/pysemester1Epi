chaine = "cgfckvb;ujb:uguy"

resultat = ""

for caractere in chaine:
    if caractere.isalpha():
        resultat = resultat + caractere

print("Chaîne avec uniquement les lettres :", resultat)