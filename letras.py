import turtle
import colorsys


t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("white")

t.speed(0)
t.hideturtle()


size = 25


n = 80
h = 0


def square(x, y, color):

    t.penup()
    t.goto(x, y)
    t.pendown()

    t.fillcolor(color)

    t.begin_fill()

    for _ in range(4):
        t.forward(size)
        t.left(90)

    t.end_fill()

pixels = [

"11111111111111111111111",
"10000000000000000000001",
"10110110101100111011101",
"10010100001010101010101",
"10001000101010101010101",
"10010100101010101010101",  
"10110110101100111011101",
"10000000000000000000001", 
"10001111101010111110001", 
"10001000001010100010001", 
"10001111101100011100001",
"10000000101010100010001",  
"10001111101010111110001",
"10000000000000000000001",
"11111111111111111111111"

]

# Posición inicial
y = size * (len(pixels) // 2)

# DIBUJAR
for row in pixels:

    x = -size * (len(row) // 2)

    for pixel in row:

        if pixel == "1":

            # Color
            color = "black"

            square(x, y, color)

            h += 1 / n

        x += size

    y -= size

turtle.done()
