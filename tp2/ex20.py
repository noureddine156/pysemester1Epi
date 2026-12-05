date = input("Entrez une date (jj/mm/aaaa) : ")

elements = date.split('/')

jour = elements[0]
mois = elements[1]
annee = elements[2]

print("Annee :", annee)
print("Mois :", mois)
print("Jour :", jour)