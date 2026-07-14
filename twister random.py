import random

def say(part, color):
    print(part + " on " + color)
    
colors = ["red", "blue", "green", "yellow"]
bodyParts = ["right foot", "left foot", "right hand", "left hand"]
while True:
    say(random.choice(bodyParts), random.choice(colors))
    input("press return to go again")


