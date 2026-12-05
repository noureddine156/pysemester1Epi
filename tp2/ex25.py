chaine = input("Entrez les informations : ")

champs = chaine.split('|')

matricule = champs[0]
nom = champs[1]
note1 = float(champs[2])
note2 = float(champs[3])
note3 = float(champs[4])

moyenne = (note1 + note2 + note3) / 3

print("----- Résultat de l'étudiant -----")
print("Matricule :", matricule)
print("Nom :", nom)
print("Note 1 :", note1)
print("Note 2 :", note2)
print("Note 3 :", note3)
print("Moyenne :", moyenne)