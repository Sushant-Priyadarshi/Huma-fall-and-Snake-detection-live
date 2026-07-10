import cv2
from snake_detection import detect_snake
from fall_detection import detect_fall_multi
from fall_detection import play_snake_alert_sound  # Or wherever it's defined
import threading

# Initialize video capture
cap = cv2.VideoCapture("snake.mp4")  # Change to 0 for webcam

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_snake = frame.copy()
    frame_fall = frame.copy()

    # Detect snake
    snake_detected, frame_snake = detect_snake(frame_snake)

    # Detect fall using YOLO + MediaPipe
    fall_detected, frame_fall = detect_fall_multi(frame_fall)

    # Combine frames
    if frame_snake.shape != frame_fall.shape:
        frame_fall = cv2.resize(frame_fall, (frame_snake.shape[1], frame_snake.shape[0]))
    output = cv2.addWeighted(frame_snake, 0.5, frame_fall, 0.5, 0)

    # Annotations
    if snake_detected:
        cv2.putText(output, "Snake Detected!", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        threading.Thread(target=play_snake_alert_sound, daemon=True).start()

    if fall_detected:
        cv2.putText(output, "Fall Detected!", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    cv2.imshow("Detection Output", output)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
