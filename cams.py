import cv2
from tkinter import messagebox
import os
from multiprocessing import Process
import tools

camProcesses = {}
def run_cam(index):
    directoryRecordings = f"recordings ({index})"
    directoryScreenshots = f"screenshots ({index})"
    cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    cap = cv2.VideoCapture(index)

    if not cap.isOpened():
        messagebox.showerror("Error", f"Cannot open camera {index}")
        return

    tools.create_dirs(directoryRecordings, directoryScreenshots)

    fourcc = cv2.VideoWriter_fourcc(*'XVID')

    actual_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    actual_resolution = (actual_width, actual_height)

    print(f"Camera {index} resolution: {actual_resolution}")

    out = cv2.VideoWriter(os.path.join(directoryRecordings, tools.datetime.datetime.now().strftime("%d-%m-%Y") + ".avi"),
                          fourcc, 20.0, actual_resolution)

    isPrintingFace = False
    while True:
        run, frame = cap.read()
        if not run:
            break

        frame = cv2.resize(frame, actual_resolution)
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        face_detection = cascade.detectMultiScale(gray_frame, 1.1, 13)
        if cv2.waitKey(1) & 0xFF == ord('e'):
            if isPrintingFace:
                isPrintingFace = False
            else:
                isPrintingFace = True
        for (x, y, w, h) in face_detection:
            crop_frame = frame[y:y + h, x:x + w]
            if isPrintingFace:
                tools.make_screenshot(crop_frame, directoryScreenshots)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
        if cv2.waitKey(1) & 0xFF == ord('s'):
            tools.make_screenshot(frame, directoryScreenshots)

        if tools.datetime.datetime.now().strftime("%I:%M:%S %p") == "12:00:00 AM":
            out = tools.change_recording(out, directoryRecordings, fourcc)

        tools.show_time(frame)
        out.write(frame)
        cv2.imshow(f"Camera {index}", frame)

    cap.release()
    out.release()
    cv2.destroyAllWindows()

def start_camera(index):
    if index in camProcesses and camProcesses[index].is_alive():
        print(f"Camera {index} is already running.")
    else:
        print(f"Starting camera {index}...")
        p = Process(target=run_cam, args=(index,))
        p.start()
        camProcesses[index] = p
        
def stop_camera(index):
    if index in camProcesses and camProcesses[index].is_alive():
            print(f"Stopping camera {index}...")
            camProcesses[index].terminate()
            camProcesses[index].join()
            del camProcesses[index]
    else:
        print(f"Camera {index} is not running.")

def cleanup_dead_cameras():
    for index in list(camProcesses.keys()):
        if not camProcesses[index].is_alive():
            camProcesses[index].join()
            del camProcesses[index]