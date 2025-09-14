import os
import cv2
import datetime

resolution = (920, 640)

def create_dirs(directoryRecordings, directoryScreenshots):
    os.makedirs(directoryRecordings, exist_ok=True)
    os.makedirs(directoryScreenshots, exist_ok=True)

def make_screenshot(frame, directoryScreenshots):
    filename = datetime.datetime.now().strftime("%I-%M-%S %p  %d-%m-%Y") + ".jpg"
    cv2.imwrite(os.path.join(directoryScreenshots, filename), frame)

def change_recording(out, directoryRecordings, fourcc):
    out.release()
    new_filename = datetime.datetime.now().strftime("%d-%m-%Y") + ".avi"
    return cv2.VideoWriter(os.path.join(directoryRecordings, new_filename), fourcc, 20.0, resolution)

def show_time(frame):
    cv2.putText(frame, datetime.datetime.now().strftime("%I:%M:%S %p"), (10, 30),
                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 1)
    cv2.putText(frame, datetime.datetime.now().strftime("%d-%m-%Y"), (10, 60),
                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 1)