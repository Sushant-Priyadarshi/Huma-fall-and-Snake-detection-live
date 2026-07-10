import cv2
import threading
import time
from snake_detection import detect_snake
from email_alert import send_email_async
from ultralytics import YOLO
from pygame import mixer

# Try to initialize mixer safely
try:
    mixer.init()
    AUDIO_AVAILABLE = True
except Exception as e:
    print("Audio init failed:", e)
    AUDIO_AVAILABLE = False

# Sound alert functions
def play_snake_alert_sound():
    if AUDIO_AVAILABLE:
        try:
            mixer.music.load("snake_alert.wav")
            mixer.music.play()
        except Exception as e:
            print(f"Snake sound error: {e}")

def play_fall_alert_sound():
    if AUDIO_AVAILABLE:
        try:
            mixer.music.load("fall_alert.wav")
            mixer.music.play()
        except Exception as e:
            print(f"Fall sound error: {e}")

# YOLO model setup
yolo_model = YOLO("yolov8n.pt")  # Replace with your custom-trained model path
fall_aspect_ratio_threshold = 1.2  # Width/height ratio

# Email cooldown setup
last_fall_email_time = 0
fall_email_cooldown = 60  # seconds

def detect_fall_multi(frame):
    global last_fall_email_time
    fall_detected = False
    results = yolo_model(frame, classes=[0], verbose=False)  # Detect only 'person' class

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            width = x2 - x1
            height = y2 - y1
            aspect_ratio = width / (height + 1e-6)

            if aspect_ratio > fall_aspect_ratio_threshold:
                fall_detected = True
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, "Fall Detected", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            else:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, "Standing", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    if fall_detected:
        threading.Thread(target=play_fall_alert_sound, daemon=True).start()

        if time.time() - last_fall_email_time > fall_email_cooldown:
            last_fall_email_time = time.time()
            threading.Thread(target=send_email_async, kwargs={
                "subject": "🤕 Fall Detected!",
                "body": "Warning! A fall has been detected by the surveillance system.",
                "frame": frame
            }, daemon=True).start()

    return fall_detected, frame
