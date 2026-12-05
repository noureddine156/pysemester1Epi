caractere = input("Entrez un caractère : ")

match caractere:
    case "a" | "e" | "i" | "o" | "u" | "y":
        print("Voyelle")

    case "b" | "c" | "d" | "f" | "g" | "h" | "j" | "k" | "l" | "m" | "n" | "p" | "q" | "r" | "s" | "t" | "v" | "w" | "x" | "z":
        print("Consonne")

    case "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9":
        print("Chiffre")

    case _:
        print("Symbole")