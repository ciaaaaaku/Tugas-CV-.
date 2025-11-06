import cv2
import matplotlib.pyplot as plt

# Baca gambar dan ubah ke grayscale
img = cv2.imread('pantai.jpg', cv2.IMREAD_GRAYSCALE)

# Lakukan histogram equalization
equalized = cv2.equalizeHist(img)

# Tampilkan hasil
plt.figure(figsize=(10,4))
plt.subplot(1,2,1), plt.imshow(img, cmap='gray'), plt.title('Original')
plt.subplot(1,2,2), plt.imshow(equalized, cmap='gray'), plt.title('Equalized')
plt.show()
