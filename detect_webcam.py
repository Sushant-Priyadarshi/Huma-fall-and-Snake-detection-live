import cv2
import threading
from snake_detection import detect_snake,play_alert_sound
from fall_detection import detect_fall_multi

# Initialize video capture (0 = default webcam, 1 = external webcam)
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Copy original frame for both modules
    frame_snake = frame.copy()
    frame_fall = frame.copy()

    # Snake Detection
    snake_detected, frame_snake = detect_snake(frame_snake)
    if snake_detected:
        cv2.putText(frame_snake, "Snake Detected!", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        threading.Thread(target=play_alert_sound, daemon=True).start()

    # Fall Detection
    fall_detected, frame_fall = detect_fall_multi(frame_fall)
    if fall_detected:
        cv2.putText(frame_fall, "Fall Detected!", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    # Combine frames
    if frame_snake.shape != frame_fall.shape:
        frame_fall = cv2.resize(frame_fall, (frame_snake.shape[1], frame_snake.shape[0]))
    output = cv2.addWeighted(frame_snake, 0.5, frame_fall, 0.5, 0)

    # Display the output
    cv2.imshow("Live Detection", output)

    # Break the loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
