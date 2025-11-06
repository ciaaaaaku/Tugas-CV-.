import cv2
import numpy as np
import os
import sys

# === Ganti path sesuai lokasi file gambar kamu ===
path = r"D:\LATIHANQUU\teratai.jpeg"

# Pastikan file ada
if not os.path.exists(path):
    print(f"⚠️ File tidak ditemukan: {path}")
    sys.exit(1)

# Membaca gambar
image = cv2.imread(path)

# Cek apakah berhasil dibaca
if image is None:
    print("⚠️ Gagal membaca gambar. Periksa format file dan integritasnya.")
    sys.exit(1)
else:
    # Menampilkan gambar asli
    cv2.imshow("Original", image)

    # Membuat gambar lebih terang (menambah brightness)
    # cv2.add akan otomatis melakukan clipping ke [0,255] untuk uint8
    M = np.ones(image.shape, dtype="uint8") * 100
    added = cv2.add(image, M)
    cv2.imshow("Added (Lebih Terang)", added)

    # Membuat gambar lebih gelap (mengurangi brightness)
    M = np.ones(image.shape, dtype="uint8") * 50
    subtracted = cv2.subtract(image, M)
    cv2.imshow("Subtracted (Lebih Gelap)", subtracted)

    # Menyimpan hasil ke file baru
    out_dir = r"D:\LATIHANQUU"
    if not os.path.exists(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    out1 = os.path.join(out_dir, "hasil_terang.jpeg")
    out2 = os.path.join(out_dir, "hasil_gelap.jpeg")
    cv2.imwrite(out1, added)
    cv2.imwrite(out2, subtracted)
    print("✅ Gambar berhasil disimpan:")
    print(f"   - {out1}")
    print(f"   - {out2}")

    # Tunggu tombol ditekan, lalu tutup semua jendela
    cv2.waitKey(0)
    cv2.destroyAllWindows()
