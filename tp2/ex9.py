mot = input("Entrez un mot : ")

inverse = ""

for i in range(len(mot) - 1, -1, -1):
    inverse = inverse + mot[i]

if mot == inverse:
    print("Le mot est un palindrome.")
else:
    print("Le mot n'est pas un palindrome.")