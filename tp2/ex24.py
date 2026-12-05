produits = input("Entrez les produits (produit:prix) : ")

liste = produits.split(',')

total = 0

for produit in liste:
    parties = produit.split(':')

    nom = parties[0]
    prix = float(parties[1])

    total = total + prix

print("Prix total :", total)