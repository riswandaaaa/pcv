# Riset Deteksi Objek: cv2.findContours() dan RETR_EXTERNAL

## 1. Fungsi cv2.findContours()

### 1.1 Pengertian

`cv2.findContours()` adalah fungsi pada library **OpenCV (cv2)** yang digunakan untuk **mendeteksi kontur atau batas tepi dari suatu objek** pada gambar.  
Kontur adalah **kurva yang menghubungkan titik-titik pada batas suatu objek yang memiliki intensitas warna yang sama**.  

Fungsi ini sering digunakan pada aplikasi:
- Deteksi objek (object detection)
- Pengenalan bentuk (shape recognition)
- Pelacakan objek (object tracking)
- Penghitungan luas dan keliling objek
- Segmentasi citra (image segmentation)


### 1.2 Cara Kerja

Agar `cv2.findContours()` bisa bekerja, gambar harus terlebih dahulu **diubah menjadi biner (hitam-putih)**.  
- Warna **putih (255)** dianggap sebagai bagian **objek**.  
- Warna **hitam (0)** dianggap sebagai **latar belakang**.

Fungsi ini kemudian akan melakukan:
1. **Pencarian tepi (edge tracing)** dari area putih.
2. **Menelusuri setiap batas objek** menggunakan algoritma *Suzuki85* (algoritma deteksi kontur pada OpenCV).
3. Menghasilkan daftar koordinat setiap titik pada batas objek (kontur).


### 1.3 Sintaks

```python
contours, hierarchy = cv2.findContours(image, mode, method)
