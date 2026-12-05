phrase = input("Entrez une phrase : ")

mots = phrase.split()

nouvelle_phrase = ""

for i in range(len(mots) - 1, -1, -1):
    nouvelle_phrase = nouvelle_phrase + mots[i] + " "

print("Phrase inversée :", nouvelle_phrase)