import cv2
import numpy as np

def find_tomato(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print("❌ Gagal memuat gambar.")
        return

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Rentang warna hijau & merah untuk tomat
    lower_green = np.array([35, 70, 70])
    upper_green = np.array([85, 255, 255])
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([179, 255, 255])

    # Mask warna
    mask_green = cv2.inRange(hsv, lower_green, upper_green)
    mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask_red = cv2.add(mask_red1, mask_red2)

    # Gabungkan mask merah dan hijau
    mask_total = cv2.add(mask_green, mask_red)

    # --- Perbaikan: hilangkan noise & gabungkan area tomat ---
    kernel = np.ones((7, 7), np.uint8)
    mask_clean = cv2.morphologyEx(mask_total, cv2.MORPH_CLOSE, kernel)
    mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_OPEN, kernel)

    # Temukan kontur
    contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    jumlah_tomat = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 2000:  # area minimum dinaikkan agar daun kecil tidak terhitung
            jumlah_tomat += 1
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(img, f"Tomat {jumlah_tomat}", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

    # Tampilkan hasil
    cv2.putText(img, f"Jumlah tomat: {jumlah_tomat}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    cv2.imshow("Deteksi Tomat", img)
    cv2.imshow("Mask", mask_clean)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    find_tomato("tomat h2.jpg")
