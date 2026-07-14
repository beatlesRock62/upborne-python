alienDictionary = {
    "we": "vorag",
    "come": "thang",
    "in": "zon",
    "peace": "argh",
    "hello": "kodar",
    "can": "znak",
    "i": "az",
    "borrow": "liftit",
    "some": "blorps",
    "rocket": "upgoer",
    "fuel": "kakboom",
    "please": "selpin",
    "don't": "baaaaaaaaaaaaaaarn",
    "shoot": "flabil",
    "welcome": "unkip",
    "our": "mandig",
    "new": "druls",
    "alien": "maranquin",
    "overlords": "bap",
    "need": "chupchalp",
    "want": "hopahopa"}
englishPhrase = input("Please enter an English word or phrase to translate into Koblicus: ")
englishWords = englishPhrase.lower().split()
alienWords = []
for word in englishWords:
    if word in alienDictionary:
        alienWords.append(alienDictionary[word])
    else:
        alienWords.append(word)
print("In Koblicus, say: ", " ".join(alienWords))
