email = input("Entrez votre adresse e-mail : ")

if email.count('@') == 1:
    parties = email.split('@')

    utilisateur = parties[0]
    domaine = parties[1]

    print("Nom d'utilisateur :", utilisateur)
    print("Domaine :", domaine)
else:
    print("Adresse e-mail invalide : elle doit contenir exactement un @.")