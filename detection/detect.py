from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

def detect_objects(video_path):
    cap = cv2.VideoCapture(video_path)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        detections = []

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]

                if label in ["car", "truck", "bus"]:
                    detections.append({
                        "label": label,
                        "bbox": box.xyxy.tolist()
                    })

        yield detections

    cap.release()
