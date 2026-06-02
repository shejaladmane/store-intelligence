import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

video = cv2.VideoCapture("videos/CAM 3.mp4")

frame_count = 0
max_frames = 1000   # process only first 1000 frames

while True:
    ret, frame = video.read()

    if not ret:
        break

    frame_count += 1

    if frame_count > max_frames:
        break

    # process every 10th frame
    if frame_count % 10 != 0:
        continue

    frame = cv2.resize(frame, (640, 360))

    results = model(frame, verbose=False)

    person_count = 0

    for box in results[0].boxes:
        if int(box.cls[0]) == 0:
            person_count += 1

    print(f"Frame {frame_count}: Persons = {person_count}")

video.release()

print("Processing Completed")