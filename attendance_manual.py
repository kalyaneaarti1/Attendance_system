import sqlite3
import datetime
import csv
import os

def get_students():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()
    cursor.execute("SELECT roll_no, name FROM students")
    students = cursor.fetchall()
    conn.close()
    return students


def mark_attendance(class_name):
    date = datetime.date.today().strftime("%d-%m-%Y")
    students = get_students()

    os.makedirs("attendance", exist_ok=True)
    csv_file = f"attendance/{class_name}_{date}.csv"

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Class", "Roll No", "Name", "Status"])

        for roll_no, name in students:
            status = input(f"{roll_no} - {name} (P/A): ").upper()
            if status not in ["P", "A"]:
                status = "A"

            writer.writerow([date, class_name, roll_no, name, status])

            cursor.execute("""
            INSERT INTO attendance 
            (date, class_name, roll_no, name, status)
            VALUES (?, ?, ?, ?, ?)
            """, (date, class_name, roll_no, name, status))

    conn.commit()
    conn.close()

    print("✅ Attendance marked successfully")


# ---------- MAIN ----------
print("=== Manual Attendance Module ===")
class_name = input("Enter Class Name: ")
mark_attendance(class_name)

