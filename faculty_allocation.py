import sqlite3

def add_faculty(name):
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO faculty (faculty_name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    print("✅ Faculty added successfully")


def allocate_class(class_name, subject, faculty_name, time_slot):
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO class_allocation 
    (class_name, subject, faculty_name, time_slot)
    VALUES (?, ?, ?, ?)
    """, (class_name, subject, faculty_name, time_slot))

    conn.commit()
    conn.close()
    print("✅ Class allocated successfully")


# ---------- MAIN ----------
print("=== Faculty & Class Allocation ===")

print("\n1. Add Faculty")
print("2. Allocate Class")

choice = input("Enter choice (1 or 2): ")

if choice == "1":
    fname = input("Enter Faculty Name: ")
    add_faculty(fname)

elif choice == "2":
    class_name = input("Enter Class (e.g. TY-CSE): ")
    subject = input("Enter Subject: ")
    faculty_name = input("Enter Faculty Name: ")
    time_slot = input("Enter Time Slot (e.g. 10-11 AM): ")

    allocate_class(class_name, subject, faculty_name, time_slot)

else:
    print("Invalid choice")

