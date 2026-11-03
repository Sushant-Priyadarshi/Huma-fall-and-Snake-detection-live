# Human Fall and Snake Detection System

A real-time computer vision project that detects **human falls** and **snakes** from video, so that people can be alerted quickly. It is built with YOLOv8, OpenCV and Streamlit, and has a simple web interface that anyone can use without touching the code.

🏆 Placed **4th at TechFest 2025**

---

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Overview

Falls are a serious risk for elderly people and patients who are alone, and snake bites are a real danger in many parts of India. This project uses a camera feed and a trained deep learning model to watch for both situations automatically and warn the user when one is detected.

This was developed as a college project at Techno Bengal Institute of Technology, Kolkata (MAKAUT).

---

## Features

- Detects human falls in video
- Detects snakes in video
- Works with uploaded video files and a live camera feed
- Draws boxes and labels on the detected objects
- Easy web interface built with Streamlit
- Runs on a normal laptop (a GPU makes it faster but is not required)

---

## How It Works

1. The user uploads a video or starts the camera in the Streamlit app.
2. OpenCV reads the video one frame at a time.
3. Each frame is passed to the YOLOv8 model.
4. The model finds humans, falls and snakes and gives each a confidence score.
5. OpenCV draws boxes and labels on the frame.
6. Streamlit shows the processed video and the detection result on the screen.

---

## Tech Stack

| Part | Tool |
|------|------|
| Language | Python |
| Detection model | YOLOv8 (Ultralytics) |
| Video processing | OpenCV |
| Web interface | Streamlit |

---

## Project Structure

```
human-fall-streamlit-2/
│
├── app.py              # Main Streamlit app
├── requirements.txt    # Python libraries needed
├── models/             # Trained model weights
├── sample_videos/      # Test videos (optional)
└── README.md           # This file
```

---

## Installation

**Requirements:** Python 3.8 or higher

1. Clone the repository
   ```
   git clone https://github.com/Sushant-Priyadarshi/human-fall-streamlit-2.git
   cd human-fall-streamlit-2
   ```

2. (Optional) Create a virtual environment
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   On Mac or Linux, use `source venv/bin/activate` instead of the second line.

3. Install the libraries
   ```
   pip install -r requirements.txt
   ```

---

## Usage

1. Start the app
   ```
   streamlit run app.py
   ```

2. Your browser will open the app automatically. If it does not, go to `http://localhost:8501`.

3. Choose to upload a video or use the camera.

4. Watch the detections appear on the screen in real time.

---

## Screenshots

Add screenshots of your app here. Put the images in a folder called `screenshots` and link them like this:

```
![Fall Detection](screenshots/fall.png)
![Snake Detection](screenshots/snake.png)
```

---

## Limitations

- Accuracy depends on lighting, camera angle and video quality
- Fast or unusual movements can sometimes be mistaken for a fall
- Snakes that blend into the background may be missed
- Speed on a CPU is lower than on a GPU

---

## Future Improvements

- Send an alert (SMS, email or app notification) when a fall or snake is detected
- Train on a larger and more varied dataset for better accuracy
- Support multiple cameras at once
- Run on small devices like Raspberry Pi

---

## Author

**Sushant Priyadarshi**
B.Tech CSE (AI & ML), Techno Bengal Institute of Technology, Kolkata

[GitHub](https://github.com/Sushant-Priyadarshi) | [LinkedIn](https://www.linkedin.com/in/sushant-priyadarshi-6067202bb)
