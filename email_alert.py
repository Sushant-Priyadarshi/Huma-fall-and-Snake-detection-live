import threading
import time
import os
import mimetypes
import cv2
from email.message import EmailMessage
import smtplib

EMAIL_ADDRESS = 'youtube.108@yahoo.com'
EMAIL_PASSWORD = 'wrylqhvkbveonovc'
EMAIL_COOLDOWN = 60  # seconds
TEMP_IMAGE_PATH = "email_frame.jpg"

last_email_time = {}  # Separate cooldown tracking for subject types

def send_email_alert(subject, body, frame=None, attachment=None, to='facebook.an.108@gmail.com'):
    global last_email_time

    now = time.time()
    last_time = last_email_time.get(subject, 0)
    if now - last_time < EMAIL_COOLDOWN:
        print(f"⏳ Skipping email: Cooldown active for '{subject}' ({EMAIL_COOLDOWN - int(now - last_time)}s remaining)")
        return

    # Save frame to image file if provided
    image_path = None
    if attachment and os.path.exists(attachment):
        image_path = attachment
    elif frame is not None:
        image_path = TEMP_IMAGE_PATH
        try:
            cv2.imwrite(image_path, frame)
        except Exception as e:
            print(f"❌ Failed to save image: {e}")
            image_path = None

    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to
    msg.set_content(body)

    # Attach image if available
    if image_path and os.path.exists(image_path):
        with open(image_path, 'rb') as img:
            img_data = img.read()
            mime_type, _ = mimetypes.guess_type(image_path)
            maintype, subtype = mime_type.split('/')
            msg.add_attachment(img_data, maintype=maintype, subtype=subtype, filename=os.path.basename(image_path))

    try:
        with smtplib.SMTP_SSL('smtp.mail.yahoo.com', 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
            print(f"✅ Email sent: {subject}")
            last_email_time[subject] = now
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

def send_email_async(subject, body, frame=None, attachment=None, to='facebook.an.108@gmail.com'):
    thread = threading.Thread(target=send_email_alert, kwargs={
        "subject": subject,
        "body": body,
        "frame": frame,
        "attachment": attachment,
        "to": to
    })
    thread.daemon = True
    thread.start()
