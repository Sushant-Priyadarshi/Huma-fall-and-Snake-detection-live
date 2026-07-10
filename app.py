import streamlit as st
import cv2
import tempfile
import os
import numpy as np
import time
from datetime import datetime
from fall_detection import detect_fall_multi
from snake_detection import detect_snake
from email_alert import send_email_async

st.set_page_config(page_title="Fall & Snake Detection", layout="wide")
st.title("🧠 Fall & Snake Detection System")

mode = st.sidebar.radio("Select Input Source", ["📁 MP4 Video", "📷 Webcam", "🌐 CCTV Stream"])

def process_frame(frame):
    fall_detected, frame = detect_fall_multi(frame)
    snake_detected, frame = detect_snake(frame)

    if fall_detected or snake_detected:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.jpg"
        cv2.imwrite(filename, frame)

        subject = "🚨 Alert: Fall and/or Snake Detected!"
        body = "Fall and/or snake was detected. Screenshot attached."
        send_email_async(subject=subject, body=body, frame=frame)

    return frame

def run_on_video(video_path):
    cap = cv2.VideoCapture(video_path)
    stframe = st.empty()
    play = st.checkbox("▶️ Play Video", value=True)
    stop = st.button("⏹ Stop Video")

    while cap.isOpened():
        if stop:
            break
        if play:
            ret, frame = cap.read()
            if not ret:
                break
            frame = process_frame(frame)
            stframe.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
        else:
            time.sleep(0.1)

    cap.release()

def run_on_webcam():
    cap = cv2.VideoCapture(1)
    stframe = st.empty()
    play = st.checkbox("▶️ Enable Webcam", value=True)
    stop = st.button("⏹ Stop Webcam")

    while True:
        if stop:
            break
        if play:
            ret, frame = cap.read()
            if not ret:
                break
            frame = process_frame(frame)
            stframe.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
        else:
            time.sleep(0.1)

    cap.release()
    cv2.destroyAllWindows()

def run_on_cctv(rtsp_url):
    cap = cv2.VideoCapture(rtsp_url)
    stframe = st.empty()
    play = st.checkbox("▶️ Connect to CCTV", value=True)
    stop = st.button("⏹ Stop CCTV Stream")

    while cap.isOpened():
        if stop:
            break
        if play:
            ret, frame = cap.read()
            if not ret:
                st.warning("⚠️ Unable to read from CCTV stream.")
                break
            frame = process_frame(frame)
            stframe.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
        else:
            time.sleep(0.1)

    cap.release()

# Input mode selection
if mode == "📁 MP4 Video":
    uploaded_file = st.file_uploader("Upload MP4 file", type=["mp4"])
    if uploaded_file:
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_file.read())
        run_on_video(tfile.name)

elif mode == "📷 Webcam":
    st.info("Click the checkbox to enable webcam. Press ⏹ Stop to end.")
    run_on_webcam()

elif mode == "🌐 CCTV Stream":
    cctv_url = st.text_input("Enter RTSP/HTTP stream URL")
    if cctv_url:
        run_on_cctv(cctv_url)