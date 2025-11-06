import cv2
import numpy as np

# Membuat kanvas hitam berukuran 400x400 piksel
canvas = np.zeros((400, 400, 3), dtype="uint8")

# Membuat garis hijau tipis dari kiri atas ke kanan bawah
cv2.line(canvas, (0, 0), (400, 400), (0, 255, 0), 1)

# Membuat garis merah tebal dari kiri bawah ke kanan atas
cv2.line(canvas, (0, 400), (400, 0), (0, 0, 255), 5)

# Membuat persegi hijau di pojok kiri atas
cv2.rectangle(canvas, (20, 20), (80, 80), (0, 255, 0), 1)

# Membuat persegi panjang merah di bagian tengah bawah
cv2.rectangle(canvas, (150, 250), (300, 280), (0, 0, 255), 3)

# Membuat persegi panjang biru vertikal di tengah kanan
cv2.rectangle(canvas, (250, 120), (280, 220), (255, 0, 0), -1)

# Menampilkan hasil gambar
cv2.imshow("Canvas", canvas)

# Tunggu hingga tombol ditekan lalu tutup jendela
cv2.waitKey(0)
cv2.destroyAllWindows()
