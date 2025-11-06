import cv2, matplotlib.pyplot as plt

# Baca gambar dan ubah ke grayscale
img = cv2.imread(r"D:\ShiftGambar\dino.jpeg", cv2.IMREAD_GRAYSCALE)

# Lakukan histogram equalization
equalized = cv2.equalizeHist(img)

# Tampilkan gambar asli dan hasilnya
plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Asli')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(equalized, cmap='gray')
plt.title('Setelah Equalization')
plt.axis('off')

plt.suptitle('Histogram Equalization')
plt.show()
