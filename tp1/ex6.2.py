import math
import cmath

a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))

# Cas où a = 0
if a == 0:

    if b == 0:
        if c == 0:
            print("Une infinité de solutions")
        else:
            print("Aucune solution")
    else:
        x = -c / b
        print("Solution unique :", x)

else:
    # Calcul du discriminant
    delta = b**2 - 4*a*c

    print("Delta =", delta)

    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)

        print("Deux solutions réelles :")
        print("x1 =", x1)
        print("x2 =", x2)

    elif delta == 0:
        x = -b / (2*a)

        print("Une solution réelle double :")
        print("x =", x)

    else:
        print("Aucune solution dans R")

        choix = input("Voulez-vous chercher les solutions dans C ? (o/n) : ")

        if choix.lower() == "o":
            x1 = (-b + cmath.sqrt(delta)) / (2*a)
            x2 = (-b - cmath.sqrt(delta)) / (2*a)

            print("Deux solutions complexes :")
            print("x1 =", x1)
            print("x2 =", x2)

        else:
            print("Aucune solution dans R")