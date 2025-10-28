import cv2

# Baca gambar
img = cv2.imread('tomat h2.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold untuk membuat gambar biner
_, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

# Temukan kontur
contours, hierarchy = cv2.findContours(
    thresh, 
    cv2.RETR_EXTERNAL, 
    cv2.CHAIN_APPROX_SIMPLE
)

# Gambar semua kontur
cv2.drawContours(img, contours, -1, (0, 255, 0), 2)

cv2.imshow('Kontur', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
