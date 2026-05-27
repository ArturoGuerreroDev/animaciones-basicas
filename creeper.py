import turtle
import colorsys

# Configuración
t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("black")

t.speed(0)
t.hideturtle()

# Variables de color
n = 60
h = 0

# Tamaño de dibujo
size = 300
step = 60

# Función para dibujar cuadrados
def square(x, y, color):
    t.penup()
    t.goto(x, y)
    t.pendown()

    t.fillcolor(color)
    t.begin_fill()

    for _ in range(4):
        t.forward(step)
        t.left(90)

    t.end_fill()

# Diseño del creeper
pixels = [
    "1111111111",
    "1111111111",
    "1000110001",
    "1000110001",
    "1000110001",
    "1111001111",
    "1100000011",
    "1100000011",
    "1101111011",
    "1101111011",
]

# Dibujar el creeper
y = size

for row in pixels:
    x = -size

    for pixel in row:

        
        c = "green"  # Color base para el creeper
        h += 1 / n

        if pixel == "1":
            square(x, y, c)

        x += step

    y -= step

turtle.done()