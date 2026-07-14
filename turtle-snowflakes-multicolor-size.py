import random
from turtle import *

# Turtle settings
shape("turtle")
speed(10)
pensize(3)
Screen().bgcolor("aquamarine")
colors = ["blue", "purple", "cyan", "white", "yellow",
"green", "orange", "plum", "goldenrod", "lemonchiffon"]


def vshape(size):
    right(25)
    forward(size)
    backward(size)
    left(50)
    forward(size)
    backward(size)
    right(25)


def snowflakeArm(size):
    for x in range (0,4):
        forward(size)
        vshape(size)
    backward(size*4)


def snowflake(size):
    for x in range(0,12):
        color(random.choice(colors))
        snowflakeArm(size)
        right(30)


for i in range(0,15):
    size = random.randint(5,30)
    x = random.randint(-400,400)
    y = random.randint(-400,400)
    penup()
    goto(x,y)
    pendown()
    snowflake(size)
