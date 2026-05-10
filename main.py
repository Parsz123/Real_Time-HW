import cv2
import numpy as np
import os
import re

image_path = "ex_image.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Image not found.")
    exit()

processed = image.copy()

red_intensity = 0
green_intensity = 0
blue_intensity = 0


def apply_filters(img):
    result = img.copy().astype(np.int16)

    result[:, :, 2] += red_intensity
    result[:, :, 1] += green_intensity
    result[:, :, 0] += blue_intensity

    result = np.clip(result, 0, 255)

    return result.astype(np.uint8)


while True:
    processed = apply_filters(image)

    cv2.imshow("Interactive Filters", processed)

    key = cv2.waitKeyEx(1)

    if key == ord('r'):
        red_intensity += 40

    elif key == ord('g'):
        green_intensity += 40

    elif key == ord('b'):
        blue_intensity += 40

    elif key == ord('i'):
        red_intensity += 10

    elif key == ord('d'):
        blue_intensity -= 10

    elif key == 2490368:
        green_intensity += 10

    elif key == 2621440:
        red_intensity -= 10

    elif key == ord('q'):
        break

red_intensity = max(-255, min(255, red_intensity))
green_intensity = max(-255, min(255, green_intensity))
blue_intensity = max(-255, min(255, blue_intensity))

cv2.destroyAllWindows()

filename = input("Enter filename to save image: ")

filename = re.sub(r'[^a-zA-Z0-9_-]', '_', filename)

os.makedirs("images", exist_ok=True)

save_path = f"images/{filename}.jpg"

cv2.imwrite(save_path, processed)

print(f"Image saved as {save_path}")