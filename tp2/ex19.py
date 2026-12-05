chaine = "Ali;20;Tunis;15.5"

donnees = chaine.split(';')

nom = donnees[0]
age = donnees[1]
ville = donnees[2]
note = donnees[3]

print("Nom :", nom)
print("Age :", age)
print("Ville :", ville)
print("Note :", note)