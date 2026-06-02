import cv2
import pandas as pd
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

video = cv2.VideoCapture("videos/CAM 3.mp4")

data = []
frame_count = 0

while True:
    ret, frame = video.read()

    if not ret:
        break

    frame_count += 1

    if frame_count % 10 != 0:
        continue

    frame = cv2.resize(frame, (640, 360))

    results = model(frame, verbose=False)

    person_count = 0

    for box in results[0].boxes:
        if int(box.cls[0]) == 0:
            person_count += 1

    print(f"Frame {frame_count}: Persons = {person_count}")

    data.append({
        "frame": frame_count,
        "person_count": person_count
    })

video.release()

df = pd.DataFrame(data)

df.to_csv("output/store_metrics.csv", index=False)

print("CSV Generated Successfully")