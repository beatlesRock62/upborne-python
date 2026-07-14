woman = ["A scientist", "A queen", "A singer", "A magician", "A giant rabbit"]
man = ["a police officer", "revived Vasco da Gama", "a artist", "your grandfather", "a robot"]
place = ["on pluto", "in a supermarket", "on stage", "in the swimming pool", "in a mansion"]
time = ["in the middle of a song.", "while fixing the lamps.", "while drinking ketchup."]
sheWore = ["scuba diving gear.", "fairy wings.", "a paper bag.", "a egg costume."]
heWore = ["a purple suit.", "a beach towel.", "a oxygen mask.", "a jetpack."]
womanSaid = ["Who are you?", "How many beans make 5?", "why?", "What number am I thinking of?"]
manSaid = ["Beep boop.", "Don't eat frogs!", "Is it dinnertime?", "No."]
consequence = ["world peace.", "chaos.", "a giant foot squashed them.", "rainbows."]
worldSaid = ["Errant nonsense!", "Cheese is trending now!", "I'm melting!"]
import random
while True:
    print(random.choice(woman), "met", random.choice(man), random.choice(place), random.choice(time))
    print("She was wearing", random.choice(sheWore))
    print("He was wearing", random.choice(heWore))
    print("She said", random.choice(womanSaid))
    print("He said", random.choice(manSaid))
    print("The consequence was", random.choice(consequence))
    print("The world said", random.choice(worldSaid))
    print()
    input("Press return to play again.")
    print()
