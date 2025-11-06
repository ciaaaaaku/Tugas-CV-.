import cv2
import numpy as np
import matplotlib.pyplot as plt

# === Baca gambar dari lokasi di drive D ===
img = cv2.imread(r"D:\ShiftGambar\dino.jpeg")

# Cek apakah gambar berhasil dibaca
if img is None:
    print("❌ Gambar tidak ditemukan! Pastikan file 'dino.jpeg' ada di D:\\ShiftGambar.")
    exit()

# Ubah format warna BGR → RGB (agar tampil benar di matplotlib)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Ambil ukuran gambar
rows, cols, _ = img.shape

# === Fungsi untuk menggeser gambar ===
def shift_image(img, x_shift, y_shift):
    M = np.float32([[1, 0, x_shift], [0, 1, y_shift]])
    shifted = cv2.warpAffine(img, M, (cols, rows), borderValue=(0, 0, 0))
    return shifted

# Buat 3 versi gambar yang digeser
shifted_down_right = shift_image(img, 50, 50)
shifted_up_left = shift_image(img, -50, -50)
shifted_down = shift_image(img, 0, 80)

# === Tampilkan semua hasil ===
titles = ['Original', 'Shifted Down and Right', 'Shifted Up and Left', 'Shifted Down']
images = [img, shifted_down_right, shifted_up_left, shifted_down]

plt.figure(figsize=(10, 8))
for i in range(4):
    plt.subplot(2, 2, i + 1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()
