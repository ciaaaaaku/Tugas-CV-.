import turtle

# Membuat layar
screen = turtle.Screen()
screen.title("Canvas")
screen.bgcolor("black")  # latar belakang hitam

# Membuat turtle
pen = turtle.Turtle()
pen.color("white")
pen.width(2)
pen.speed(0)

# Menggambar lingkaran konsentris
radius = 30
for i in range(7):  # menggambar 7 lingkaran
    pen.penup()
    pen.goto(0, -radius)
    pen.pendown()
    pen.circle(radius)
    radius += 30

# Selesai
turtle.done()
