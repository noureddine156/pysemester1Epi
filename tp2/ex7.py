chaine ="fc,hv;vyf:n:k:u:tftttty"

while True:
    position = int(input("Entrez une position (-1 pour terminer) : "))

    if position == -1:
        break

    if 0 <= position < len(chaine):
        chaine = chaine[:position] + '?' + chaine[position + 1:]
        print("Chaîne :", chaine)
    else:
        print("Position invalide.")

print("Résultat final :", chaine)