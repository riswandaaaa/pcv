
from typing import Optional, Dict, Tuple
import numpy as np
# import cv2  # uncomment saat mengimplementasikan


def load_image(path: str):
    """Load image dari disk.
    TODO: gunakan cv2.imread dan cek apakah image berhasil dibaca.
    Return: image array atau raise exception jika gagal.
    """
    # image = cv2.imread(path)
    # if image is None:
    #     raise FileNotFoundError(f"Image not found: {path}")
    # return image
    raise NotImplementedError("load_image: implement using cv2.imread")


def create_masks_from_hsv(image) -> Tuple[np.ndarray, np.ndarray]:
    """Buat mask daun dan mask gejala dari image warna (misal HSV).

    Return: (mask_daun, mask_gejala)
    - mask_daun: binary mask (dtype uint8) dengan 255 untuk pixel daun
    - mask_gejala: binary mask (dtype uint8) dengan 255 untuk pixel gejala/rusak

    TODO: implementasikan konversi ke HSV, range threshold, morphological ops jika perlu.
    """
    # hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # mask_daun = cv2.inRange(hsv, lower_green, upper_green)
    # mask_gejala = cv2.inRange(hsv, lower_symptom, upper_symptom)
    # # opsional: bersihkan mask dengan morphological operations
    # return mask_daun, mask_gejala
    raise NotImplementedError("create_masks_from_hsv: implement mask creation")


def calculate_health_percentage(
    image_path: Optional[str] = None,
    image=None,
    mask_leaf: Optional[np.ndarray] = None,
    mask_symptom: Optional[np.ndarray] = None,
    *,
    debug: bool = False,
) -> Dict[str, float]:
    """
    Skeleton fungsi untuk menghitung area dan persentase gejala.

    Parameter (pilih salah satu cara input):
    - image_path: path ke file gambar (jika ingin function yang self-contained)
    - image: numpy array image (jika gambar sudah dibaca di luar)
    - mask_leaf: binary mask daun (jika sudah dibuat sebelumnya)
    - mask_symptom: binary mask area gejala (jika sudah dibuat sebelumnya)

    Langkah (pseudocode):
    1. Jika mask_leaf dan mask_symptom tidak diberikan:
       - baca gambar (dari image_path atau image)
       - buat mask_leaf, mask_symptom menggunakan create_masks_from_hsv()
    2. Pastikan mask berformat binary (0/255) dan dtype uint8
    3. Hitung area menggunakan cv2.countNonZero(mask)
       - area_daun = cv2.countNonZero(mask_leaf)
       - area_gejala = cv2.countNonZero(mask_symptom)
    4. Jika area_daun == 0, tangani pembagian nol (kembalikan persentase 0 atau NaN)
    5. Hitung persentase = (area_gejala / area_daun) * 100
    6. Kembalikan dict:
       {
         'area_daun': int(area_daun),
         'area_gejala': int(area_gejala),
         'persentase': float(persentase)
       }

    Return: dict
    """

    # 1. Persiapan input
    if mask_leaf is None or mask_symptom is None:
        # jika mask belum diberikan, perlu image
        if image is None and image_path is None:
            raise ValueError("Perlu image_path atau image atau mask_* untuk menghitung")
        if image is None:
            image = load_image(image_path)
        # buat masks dari image
        mask_leaf, mask_symptom = create_masks_from_hsv(image)

    # 2. Pastikan tipe dan nilai mask sesuai (pseudocode)
    # mask_leaf = ensure_binary_mask(mask_leaf)
    # mask_symptom = ensure_binary_mask(mask_symptom)

    # 3. Hitung area (gunakan cv2.countNonZero saat implementasi)
    # area_daun = cv2.countNonZero(mask_leaf)
    # area_gejala = cv2.countNonZero(mask_symptom)
    area_daun = None  # TODO: replace with actual count
    area_gejala = None  # TODO: replace with actual count

    # 4. Tangani pembagian nol
    if area_daun in (None, 0):
        persentase = 0.0
    else:
        # persentase = (area_gejala / area_daun) * 100
        persentase = None  # TODO: hitung persentase

    # Debug info
    if debug:
        print("DEBUG - area_daun:", area_daun)
        print("DEBUG - area_gejala:", area_gejala)
        print("DEBUG - persentase:", persentase)

    return {
        'area_daun': area_daun,
        'area_gejala': area_gejala,
        'persentase': persentase,
    }


if __name__ == '__main__':
    # contoh penggunaan (pseudocode)
    # result = calculate_health_percentage(image_path='path/to/daun.jpg', debug=True)
    # print(result)
    pass
