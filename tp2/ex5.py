chaine ="salut tous les monde"

i = 0

while i < len(chaine) and chaine[i] == ' ':
    i = i + 1

chaine = chaine[i:]

print("Chaîne après suppression des espaces au début :", chaine)