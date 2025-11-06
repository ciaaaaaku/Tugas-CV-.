import tkinter as tk
import random

# Membuat jendela utama
root = tk.Tk()
root.title("Canvas")

# Membuat kanvas
canvas_size = 300
canvas = tk.Canvas(root, width=canvas_size, height=canvas_size, bg="white")
canvas.pack()

# Daftar warna untuk dipilih secara acak
colors = ["red", "green", "blue", "yellow", "purple", "cyan", "orange", "pink", "lightblue", "lightgreen"]

# Gambar beberapa lingkaran besar dan kecil dengan posisi acak
for _ in range(10):
    r = random.randint(20, 180)  # jari-jari acak
    x = random.randint(-50, canvas_size)
    y = random.randint(-50, canvas_size)
    color = random.choice(colors)
    canvas.create_oval(x - r, y - r, x + r, y + r, fill=color, outline="")

# Jalankan jendela
root.mainloop()
