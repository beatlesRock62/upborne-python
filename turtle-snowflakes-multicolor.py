import random
from turtle import *

# Turtle settings
shape("turtle")
speed(10)
pensize(3)
Screen().bgcolor("aquamarine")
colors = ["blue", "purple", "cyan", "white", "yellow",
"green", "orange", "plum", "goldenrod", "lemonchiffon"]
NUM_ARMS = 48

def vshape():
    right(25)
    forward(75)
    backward(75)
    left(50)
    forward(75)
    backward(75)
    right(25)


def snowflakeArm():
    for x in range (0,5):
        forward(40)
        vshape()
    backward(200)


def snowflake():
    for x in range(0,NUM_ARMS):
        color(random.choice(colors))
        snowflakeArm()
        right(360/NUM_ARMS)


snowflake()
