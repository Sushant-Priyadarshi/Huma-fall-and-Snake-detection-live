import cv2
import time
from fall_detection import detect_fall_multi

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

        _, frame_with_detections = detect_fall_multi(frame)

        cv2.imshow("CCTV Fall Detection", frame_with_detections)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
