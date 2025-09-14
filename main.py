from multiprocessing import Process
import cams
import time
if __name__ == '__main__':
    numberOfCameras = int(input("Enter the number of cameras: "))
    
    for i in range(numberOfCameras):
        camP = Process(target=cams.run_cam, args=(i, ))
        camP.start()
        cams.camProcesses[i] = camP

    while True:
        time.sleep(0.5)
        print("\n--- Camera Control Menu ---")
        print("1. Start a camera")
        print("2. Stop a camera")
        print("3. List active cameras")
        print("4. Exit")
        choice = input("Enter your choice: ")

        cams.cleanup_dead_cameras()
        match choice:
            case '1':
                cam_index = int(input("Enter camera index to start: "))
                cams.start_camera(cam_index)
            case '2':
                cam_index = int(input("Enter camera index to stop: "))
                cams.stop_camera(cam_index)
            case '3':
                running = [i for i in cams.camProcesses if cams.camProcesses[i].is_alive()]
                print(f"Active cameras: {running}" if running else "No active cameras.")
            case '4':
                print("Exiting and cleaning up...")
                for index in list(cams.camProcesses.keys()):
                    cams.stop_camera(index)
                break
            case _:
                print("Invalid choice. Please try again.")