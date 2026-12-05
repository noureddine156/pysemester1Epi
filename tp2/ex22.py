ip = input("Entrez une adresse IP : ")

parties = ip.split('.')

if len(parties) == 4:
    a = int(parties[0])
    b = int(parties[1])
    c = int(parties[2])
    d = int(parties[3])

    if 0 <= a <= 255 and 0 <= b <= 255 and 0 <= c <= 255 and 0 <= d <= 255:
        print("Adresse IP valide")
    else:
        print("Adresse IP invalide")
else:
    print("Adresse IP invalide : il faut 4 parties.")