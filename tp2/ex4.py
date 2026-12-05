ch1="aaaaaa"
ch2="aaaaaa"

identiques = True

if len(ch1) != len(ch2):
    identiques = False
else:
    for i in range(len(ch1)):
        if ch1[i] != ch2[i]:
            identiques = False
            break

if identiques:
    print("Les deux chaînes sont identiques.")
else:
    print("Les deux chaînes sont différentes.")