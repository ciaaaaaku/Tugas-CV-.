import cv2
import os

# Path gambar (pastikan lokasi file kamu benar)
path = r"D:\LATIHANQUU\teratai.jpeg"

# Pastikan file ada
if not os.path.exists(path):
    print("❌ File tidak ditemukan di lokasi:", path)
else:
    # Baca gambar
    image = cv2.imread(path)

    # Cek apakah berhasil dibaca
    if image is None:
        print("⚠️ Gagal membaca gambar. Pastikan file 'teratai.jpeg' bisa dibuka dengan normal.")
    else:
        # Tampilkan gambar asli
        cv2.imshow("Original", image)

        # Salin gambar untuk diedit
        updated = image.copy()

        # Tambahkan kotak hijau di pojok kiri atas
        cv2.rectangle(updated, (0, 0), (150, 150), (0, 255, 0), -1)

        # Tampilkan gambar hasil edit
        cv2.imshow("Updated", updated)

        # Tunggu tombol ditekan sebelum menutup
        cv2.waitKey(0)
        cv2.destroyAllWindows()
