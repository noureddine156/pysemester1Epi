x = int(input("Entrez X : "))
y = int(input("Entrez Y : "))

op = input("Entrez l'opération (+, -, *, /) : ")

if op == "+":
    resultat = x + y
elif op == "-":
    resultat = x - y
elif op == "*":
    resultat = x * y
elif op == "/":
    resultat = x / y
else:
    resultat = "Opération invalide"

print(resultat)