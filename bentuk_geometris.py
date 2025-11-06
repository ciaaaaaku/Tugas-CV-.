import turtle

# Membuat layar/canvas
screen = turtle.Screen()
screen.title("Canvas")
screen.bgcolor("black")

# Membuat turtle
pen = turtle.Turtle()
pen.speed(0)
pen.width(3)

# ====== Gambar garis diagonal hijau ======
pen.color("green")
pen.penup()
pen.goto(-200, 200)   # pojok kiri atas
pen.pendown()
pen.goto(200, -200)   # ke pojok kanan bawah

# Gambar garis diagonal hijau lain (kebalikan)
pen.penup()
pen.goto(200, 200)    # pojok kanan atas
pen.pendown()
pen.goto(-200, -200)  # ke pojok kiri bawah

# ====== Gambar garis diagonal merah besar ======
pen.color("red")
pen.width(5)
pen.penup()
pen.goto(-200, 200)
pen.pendown()
pen.goto(200, -200)

# ====== Gambar persegi hijau kecil di kiri atas ======
pen.color("green")
pen.width(2)
pen.penup()
pen.goto(-180, 180)
pen.pendown()
for _ in range(4):
    pen.forward(40)
    pen.right(90)

# ====== Gambar persegi panjang biru vertikal ======
pen.color("blue")
pen.penup()
pen.goto(50, 50)
pen.pendown()
pen.begin_fill()
for _ in range(2):
    pen.forward(40)
    pen.right(90)
    pen.forward(100)
    pen.right(90)
pen.end_fill()

# ====== Gambar persegi panjang merah horizontal ======
pen.color("red")
pen.width(4)
pen.penup()
pen.goto(-100, -100)
pen.pendown()
for _ in range(2):
    pen.forward(150)
    pen.right(90)
    pen.forward(40)
    pen.right(90)

# Selesai
turtle.done()
