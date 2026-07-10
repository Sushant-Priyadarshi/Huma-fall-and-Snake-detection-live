from ultralytics import YOLO
import cv2
import threading
from email_alert import send_email_async
import pygame

# Load the trained YOLOv8 model
model = YOLO('snake_model3.pt')  # Make sure the path is correct

# Try to initialize pygame mixer
try:
    pygame.mixer.init()
    AUDIO_AVAILABLE = True
except Exception as e:
    print("Audio init failed:", e)
    AUDIO_AVAILABLE = False

# Play alert sound in background
def play_snake_alert_sound():
    if AUDIO_AVAILABLE:
        try:
            pygame.mixer.music.load("snake_alert.wav")
            pygame.mixer.music.play()
        except Exception as e:
            print(f"Sound playback error: {e}")

# Detect snake and trigger alerts
def detect_snake(frame):
    results = model(frame, verbose=False)
    snake_detected = False

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls] if cls < len(model.names) else "unknown"
            conf = float(box.conf[0])

            if "snake" in label.lower() and conf > 0.7:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                # Trigger alerts
                threading.Thread(target=play_snake_alert_sound, daemon=True).start()
                threading.Thread(target=send_email_async, kwargs={
                    "subject": "🐍 Snake Detected!",
                    "body": "Warning! A snake has been detected by the surveillance system.",
                    "frame": frame
                }, daemon=True).start()

                snake_detected = True

    return snake_detected, frame
