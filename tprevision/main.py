def SaisieNom():
    nom = input("Donner le nom du medicament : ")

    while nom == "" or not nom.isupper() or not nom.isalpha():
        print("Nom invalide !")
        nom = input("Donner un nom en majuscules : ")
    return nom

def VerifCodeEAN13(ch):

    if len(ch) != 13:
        return False
    if not ch.isdigit():
        return False
    S = 0
    for i in range(12):
        chiffre = int(ch[i])

        if (i + 1) % 2 == 0:
            S = S + chiffre * 3
        else:
            S = S + chiffre
    R = S % 10
    P = (10 - R) % 10
    CC = int(ch[12])
    return P == CC

def AjoutMedicament():

    libelle = input("Donner le libelle : ")

    nom = SaisieNom()

    description = input("Donner la description : ")

    prix = float(input("Donner le prix : "))

    quantite = int(input("Donner la quantite : "))

    code = input("Donner le code EAN13 : ")

    while not VerifCodeEAN13(code):
        print("Code EAN13 invalide !")
        code = input("Donner le code EAN13 : ")

    f = open("Médicaments.txt", "a")

    f.write(libelle + ";" + nom + ";" + description + ";"
            + str(prix) + ";" + str(quantite) + ";" + code + "\n")

    f.close()

    print("Medicament ajoute avec succes !")

def CalculPrixMoyen():

    f = open("Médicaments.txt", "r")

    somme = 0
    nb = 0

    for ligne in f:

        L = ligne.strip().split(";")

        prix = float(L[3])

        somme = somme + prix

        nb = nb + 1

    f.close()

    if nb == 0:
        return 0

    return somme / nb


def Repture(qmin):

    f = open("Médicaments.txt", "r")

    g = open("ReptureMed.txt", "w")

    for ligne in f:

        L = ligne.strip().split(";")

        libelle = L[0]
        nom = L[1]
        quantite = int(L[4])
        code = L[5]

        if quantite < qmin:

            g.write(libelle + "--" + nom + "--" + code + "\n")

    f.close()
    g.close()

    print("Fichier ReptureMed.txt cree avec succes !")

def ExtraitDict():

    D = {}

    f = open("Médicaments.txt", "r")

    for ligne in f:

        L = ligne.strip().split(";")

        nom = L[1]
        prix = float(L[3])
        quantite = int(L[4])

        D[nom] = [prix, quantite]

    f.close()

    return D


def VerifDisponible(ord):

    D = ExtraitDict()

    for nom, nbboites in ord:

        if nom not in D:
            return False

        if nbboites > D[nom][1]:
            return False

    return True


def CalculMontant(ord):

    if not VerifDisponible(ord):
        return -1

    D = ExtraitDict()

    montant = 0

    for nom, nbboites in ord:

        prix = D[nom][0]

        montant = montant + prix * nbboites

    return montant

if __name__ == "__main__":
    AjoutMedicament()
    print("Prix moyen :", CalculPrixMoyen())
    qmin = int(input("Donner la quantite minimale : "))
    Repture(qmin)

    D = ExtraitDict()
    print("Dictionnaire :", D)
    Ord = [('GLUCOPHAGE', 2), ('CLAMOXYL', 1)]
    print("Ordonnance :", Ord)
    if VerifDisponible(Ord):
        print("Tous les medicaments sont disponibles.")
    else:
        print("Certains medicaments ne sont pas disponibles.")

    montant = CalculMontant(Ord)

    if montant == -1:
        print("Impossible de calculer : medicament indisponible.")
    else:
        print("Montant a payer :", montant, "DT")

