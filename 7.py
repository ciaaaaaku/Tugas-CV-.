import cv2
import numpy as np

# Baca gambar
image_path = "d:/LATIHANQUU/teratai.jpeg"
image = cv2.imread(image_path)
if image is None:
    exit()  # keluar kalau gambar tidak ada

# Buat kotak hijau
height, width = image.shape[:2]
output = image.copy()
cv2.rectangle(output, (width//4, height//4), (width*3//4, height*3//4), (0,255,0), 3)

# Tampilkan gambar hasil
cv2.imshow("Teratai dengan Kotak Hijau", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
