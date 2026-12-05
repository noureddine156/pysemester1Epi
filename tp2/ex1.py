ch="arbinoureddine"

trouve = False

for i in range(len(ch)):
    if ch[i] == 'd':
        print("Le caractère 'd'est trouvé:", i)
        trouve = True

if not trouve:
    print("Le caractère 'd' n'existe pas dans la chaîne.")