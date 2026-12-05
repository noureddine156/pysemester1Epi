chaine = input("Entrez une chaîne : ")

voyelles = 0
consonnes = 0
chiffres = 0
symboles = 0

for caractere in chaine:
    if caractere in "aeiouAEIOU":
        voyelles = voyelles + 1
    elif caractere.isalpha():
        consonnes = consonnes + 1
    elif caractere.isdigit():
        chiffres = chiffres + 1
    else:
        symboles = symboles + 1

print("Nombre de voyelles :", voyelles)
print("Nombre de consonnes :", consonnes)
print("Nombre de chiffres :", chiffres)
print("Nombre de symboles :", symboles)