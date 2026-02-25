import cv2
import sqlite3
import os
import shutil

# ---------- Capture image using webcam ----------
def capture_image_webcam(roll_no):
    cam = cv2.VideoCapture(0)
    os.makedirs("dataset/student_images", exist_ok=True)

    while True:
        ret, frame = cam.read()
        cv2.imshow("Press S to Save | Q to Quit", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            img_path = f"dataset/student_images/{roll_no}.jpg"
            cv2.imwrite(img_path, frame)
            break
        elif key == ord('q'):
            cam.release()
            cv2.destroyAllWindows()
            return None

    cam.release()
    cv2.destroyAllWindows()
    return img_path


# ---------- Upload image from system ----------
def upload_image(roll_no):
    os.makedirs("dataset/student_images", exist_ok=True)
    source_path = input("Enter full image path: ")

    if not os.path.exists(source_path):
        print("Image file not found!")
        return None

    dest_path = f"dataset/student_images/{roll_no}.jpg"
    shutil.copy(source_path, dest_path)
    return dest_path


# ---------- Save student to database ----------
def save_student(roll_no, name, image_path):
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (roll_no, name, image_path) VALUES (?, ?, ?)",
        (roll_no, name, image_path)
    )

    conn.commit()
    conn.close()


# ---------- MAIN ----------
print("=== Student Registration ===")

roll_no = input("Enter Roll Number: ").strip()
name = input("Enter Student Name: ").strip()

if not roll_no or not name:
    print("Roll number and name are required!")
    exit()

print("\nChoose Image Input Method:")
print("1. Capture image using Webcam")
print("2. Upload image from system")

choice = input("Enter choice (1 or 2): ")

image_path = None

if choice == "1":
    image_path = capture_image_webcam(roll_no)

elif choice == "2":
    image_path = upload_image(roll_no)

else:
    print("Invalid choice!")
    exit()

if image_path is None:
    print("Image not saved. Registration failed.")
    exit()

save_student(roll_no, name, image_path)
print("✅ Student Registered Successfully!")
