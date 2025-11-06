import cv2, numpy as np, matplotlib.pyplot as plt

# Baca gambar dan ubah ke RGB
img = cv2.cvtColor(cv2.imread(r"D:\ShiftGambar\dino.jpeg"), cv2.COLOR_BGR2RGB)
r, c, _ = img.shape
center = (c // 2, r // 2)  # Titik tengah gambar

# Fungsi rotasi
def rotasi(angle):
    M = cv2.getRotationMatrix2D(center, angle, 1)
    return cv2.warpAffine(img, M, (c, r), borderValue=(0, 0, 0))

# Buat beberapa versi rotasi
imgs = [img, rotasi(45), rotasi(-90), rotasi(180)]
titles = ['Asli', 'Rotasi 45°', 'Rotasi -90°', 'Rotasi 180°']

# Tampilkan hasil
for i in range(4):
    plt.subplot(2, 2, i + 1)
    plt.imshow(imgs[i])
    plt.title(titles[i])
    plt.axis('off')
plt.show()
