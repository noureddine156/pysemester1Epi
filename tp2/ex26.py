
chaine = input("Saisir des entiers séparés par des espaces : ")
elements = chaine.split()

nombres = [int(x) for x in elements]

# Calculer les résultats
somme = sum(nombres)
minimum = min(nombres)
maximum = max(nombres)
moyenne = somme / len(nombres)

# Afficher les résultats
print("La somme est :", somme)
print("Le minimum est :", minimum)
print("Le maximum est :", maximum)
print("La moyenne est :", moyenne)
