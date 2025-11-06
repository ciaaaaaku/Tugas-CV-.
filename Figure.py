
import matplotlib.pyplot as plt
import numpy as np
import random

# Ukuran kanvas
fig, ax = plt.subplots(figsize=(5, 5))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.axis('off')  # Sembunyikan sumbu

# Warna acak
colors = ["red", "green", "blue", "yellow", "purple", "cyan", "orange", "pink", "lightblue", "lightgreen"]

# Gambar beberapa lingkaran besar dan kecil
for _ in range(10):
    r = random.uniform(1, 4)  # jari-jari acak
    x = random.uniform(0, 10)
    y = random.uniform(0, 10)
    color = random.choice(colors)
    circle = plt.Circle((x, y), r, color=color)
    ax.add_artist(circle)

plt.show()