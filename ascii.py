import cv2
import numpy as np

def img_to_ascii(image_path, new_width=100):
    img = cv2.imread(image_path)
    if img is None:
        return "Image not found"
    
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    height, width = img.shape
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.45)
    img = cv2.resize(img, (new_width, new_height))
    
    chars = ["@", "#", "8", "&", "o", ":", "*", ".", " "]
    ascii_str = ""
    for y in range(new_height):
        for x in range(new_width):
            pixel_val = img[y, x]
            ascii_str += chars[pixel_val * len(chars) // 256]
        ascii_str += "\n"
    return ascii_str

print("--- FRAME 1 ---")
print(img_to_ascii('c:\\Users\\Lenovo\\Desktop\\inviation\\frame1.jpg', 100))
print("--- FRAME 2 ---")
print(img_to_ascii('c:\\Users\\Lenovo\\Desktop\\inviation\\frame2.jpg', 100))
