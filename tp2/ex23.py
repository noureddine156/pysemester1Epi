ligne = input("Entrez les données (nom,prenom,age,ville) : ")

champs = ligne.split(',')

nom = champs[0]
prenom = champs[1]
age = champs[2]
ville = champs[3]

print("----- Fiche -----")
print("Nom :", nom)
print("Prénom :", prenom)
print("Age :", age)
print("Ville :", ville)