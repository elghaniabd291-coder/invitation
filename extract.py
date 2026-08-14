import cv2
import sys

vidcap = cv2.VideoCapture('c:\\Users\\Lenovo\\Desktop\\inviation\\1.mp4')

if not vidcap.isOpened():
    print("Erreur: Impossible d'ouvrir la vidéo.")
    sys.exit()

frames_to_extract = [0, 1, 2, 3]
for sec in frames_to_extract:
    vidcap.set(cv2.CAP_PROP_POS_MSEC, sec * 1000)
    success, image = vidcap.read()
    if success:
        path = f'c:\\Users\\Lenovo\\Desktop\\inviation\\frame{sec}.jpg'
        cv2.imwrite(path, image)
        print(f"Extracted {path}")
    else:
        print(f"Failed to extract frame at {sec}s")

vidcap.release()
