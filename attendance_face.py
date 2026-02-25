import cv2
import os
import sqlite3
import numpy as np
import datetime
import csv

DATASET_PATH = "dataset/student_images"


# ---------- Load students ----------
def get_students():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()
    cursor.execute("SELECT roll_no, name FROM students")
    students = cursor.fetchall()
    conn.close()
    return students


# ---------- Train model ----------
def train_model():
    faces = []
    labels = []

    for file in os.listdir(DATASET_PATH):
        if file.endswith(".jpg"):
            roll_no = int(file.split(".")[0])
            img_path = os.path.join(DATASET_PATH, file)
            gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

            faces.append(gray)
            labels.append(roll_no)

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))
    return recognizer


# ---------- Detect faces in frame ----------
def recognize_faces(frame, recognizer, roll_name_map, present_students):
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi = gray[y:y+h, x:x+w]
        roll_no, confidence = recognizer.predict(roi)

        if confidence < 80:
            name = roll_name_map.get(roll_no, "Unknown")
            present_students.add((roll_no, name))
            label = f"{roll_no}-{name}"
        else:
            label = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, label, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    return frame


# ---------- Webcam Attendance ----------
def webcam_attendance(class_name, recognizer, roll_name_map):
    present_students = set()
    cam = cv2.VideoCapture(0)

    print("Press Q to stop webcam")

    while True:
        ret, frame = cam.read()
        frame = recognize_faces(frame, recognizer, roll_name_map, present_students)
        cv2.imshow("Webcam Attendance", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    return present_students


# ---------- Image Attendance ----------
def image_attendance(recognizer, roll_name_map):
    present_students = set()
    image_path = input("Enter full image path: ").strip()

    if not os.path.isfile(image_path):
        print("❌ Invalid image path")
        return present_students

    frame = cv2.imread(image_path)
    frame = recognize_faces(frame, recognizer, roll_name_map, present_students)

    cv2.imshow("Image Attendance", frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return present_students


# ---------- Save Attendance ----------
def save_attendance(class_name, date, present, all_students):
    os.makedirs("attendance", exist_ok=True)
    csv_file = f"attendance/{class_name}_{date}_face.csv"

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Class", "Roll No", "Name", "Status"])

        for roll_no, name in all_students:
            status = "P" if (int(roll_no), name) in present else "A"

            writer.writerow([date, class_name, roll_no, name, status])
            cursor.execute("""
            INSERT INTO attendance
            (date, class_name, roll_no, name, status)
            VALUES (?, ?, ?, ?, ?)
            """, (date, class_name, roll_no, name, status))

    conn.commit()
    conn.close()
    print("✅ Attendance saved successfully")


# ---------- MAIN ----------
print("=== Face Recognition Attendance ===")
class_name = input("Enter Class Name: ")

print("\nChoose Attendance Mode:")
print("1. Webcam")
print("2. Image")

choice = input("Enter choice (1 or 2): ")

students = get_students()
roll_name_map = {int(r): n for r, n in students}
recognizer = train_model()
date = datetime.date.today().strftime("%d-%m-%Y")

if choice == "1":
    present = webcam_attendance(class_name, recognizer, roll_name_map)

elif choice == "2":
    present = image_attendance(recognizer, roll_name_map)

else:
    print("Invalid choice")
    exit()

save_attendance(class_name, date, present, students)

