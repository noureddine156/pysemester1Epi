moyenne = float(input("Entrez la moyenne : "))

if moyenne < 10:
    print("Redoublant")
elif moyenne < 12:
    print("Passable")
elif moyenne < 14:
    print("Assez bien")
elif moyenne < 16:
    print("Bien")
elif moyenne < 18:
    print("Très bien")
else:
    print("Excellent")