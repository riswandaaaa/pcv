import cv2
import numpy as np

# Baca gambar daun
img = cv2.imread(r"d:\projek pcv\minggu9\daun 13.jpg")

# Ubah ke HSV (agar mudah pisahkan warna)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Mask daun (warna hijau)
lower_green = np.array([25, 40, 40])
upper_green = np.array([90, 255, 255])
mask_daun = cv2.inRange(hsv, lower_green, upper_green)

# Mask area rusak (warna coklat/kuning)
lower_rusak = np.array([10, 50, 50])
upper_rusak = np.array([35, 255, 255])
mask_rusak = cv2.inRange(hsv, lower_rusak, upper_rusak)

# Hitung area
area_daun = cv2.countNonZero(mask_daun)
area_rusak = cv2.countNonZero(mask_rusak)

# Hitung persentase
persentase = (area_rusak / area_daun) * 100
print(f"Persentase kerusakan daun: {persentase:.2f}%")
