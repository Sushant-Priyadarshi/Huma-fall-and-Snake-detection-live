import cv2  
import time  
import threading  
import os  
from datetime import datetime  
from fall_detection import detect_fall_multi, play_fall_alert_sound  
from snake_detection import detect_snake, play_snake_alert_sound  
from email_alert import send_email_async  

# Ensure a folder exists for saved images  
DETECTION_IMAGE_DIR = "detections"  
os.makedirs(DETECTION_IMAGE_DIR, exist_ok=True)  

def save_detection_image(frame, tag):  
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  
    filename = f"{tag}_{timestamp}.jpg"  
    path = os.path.join(DETECTION_IMAGE_DIR, filename)  
    cv2.imwrite(path, frame)  
    return path  

def run_rtsp_detection(rtsp_url):  
    cap = cv2.VideoCapture(rtsp_url)  

    if not cap.isOpened():  
        print("❌ Failed to open CCTV stream.")  
        return  

    print("✅ CCTV stream connected. Press 'q' to quit.")  

    while True:  
        ret, frame = cap.read()  
        if not ret:  
            print("⚠️ Frame read failed. Reconnecting...")  
            time.sleep(1)  
            continue  

        # Fall Detection  
        fall_detected, fall_frame = detect_fall_multi(frame.copy())  
        if fall_detected:  
            screenshot_path = save_detection_image(fall_frame, "fall")  
            threading.Thread(target=play_fall_alert_sound, daemon=True).start()  
            threading.Thread(target=send_email_async, kwargs={  
                "subject": "🤕 Fall Detected!",  
                "body": "Warning! A fall has been detected by the surveillance system.",  
                "frame": fall_frame,  
                "attachment": screenshot_path  
            }, daemon=True).start()  

        # Snake Detection  
        snake_detected, snake_boxes, confidence = detect_snake(frame.copy())  
        for box in snake_boxes:  
            x1, y1, x2, y2 = map(int, box[:4])  
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)  
            cv2.putText(frame, f"Snake: {confidence:.2f}", (x1, y1 - 10),  
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)  

        if snake_detected:  
            screenshot_path = save_detection_image(frame, "snake")  
            threading.Thread(target=play_snake_alert_sound, daemon=True).start()  
            threading.Thread(target=send_email_async, kwargs={  
                "subject": "🐍 Snake Detected!",  
                "body": "Warning! A snake has been detected by the surveillance system.",  
                "frame": frame,  
                "attachment": screenshot_path  
            }, daemon=True).start()  

        # Display window  
        cv2.imshow("Fall & Snake Detection (CCTV)", frame)  

        if cv2.waitKey(1) & 0xFF == ord("q"):  
            break  

    cap.release()  
    cv2.destroyAllWindows()