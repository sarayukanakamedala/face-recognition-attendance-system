from deepface import DeepFace
import cv2
import os
import time

DATASET_PATH = "dataset"

cap = cv2.VideoCapture(0)

last_recognized = "Unknown"
last_recognition_time = time.time()

frame_count = 0

print("Starting Optimized Face Recognition...")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Resize for speed
    frame = cv2.resize(frame, (640, 480))

    frame_count += 1

    # Process every 10th frame
    if frame_count % 10 == 0:

        temp_image = "temp.jpg"

        cv2.imwrite(temp_image, frame)

        recognized = False

        try:

            for student_folder in os.listdir(DATASET_PATH):

                folder_path = os.path.join(DATASET_PATH, student_folder)

                for image_name in os.listdir(folder_path):

                    image_path = os.path.join(folder_path, image_name)

                    result = DeepFace.verify(
                        img1_path=temp_image,
                        img2_path=image_path,
                        model_name="ArcFace",
                        enforce_detection=False
                    )

                    if result["verified"]:

                        recognized = True

                        last_recognized = student_folder

                        last_recognition_time = time.time()

                        break

                if recognized:
                    break

        except Exception as e:
            print("Error:", e)

    # Recognition smoothing
    if time.time() - last_recognition_time < 2:

        cv2.putText(
            frame,
            f"Recognized: {last_recognized}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    else:

        cv2.putText(
            frame,
            "Unknown Face",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    cv2.imshow("AI Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()