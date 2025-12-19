import cv2
import matplotlib.pyplot as plt

image = cv2.imread("./An-example-of-extracting-background-from-T1-weighted-MRI-a-the-original-T1-weight-MRI_Q320.jpg", 0)

median_filtered = cv2.medianBlur(image, 5)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Original Image")
plt.imshow(image, cmap='gray')
plt.axis("off")

plt.subplot(1,2,2)
plt.title("Median Filtered Image")
plt.imshow(median_filtered, cmap='gray')
plt.axis("off")

plt.show()