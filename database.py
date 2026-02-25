import sqlite3

# ---------- STUDENT TABLE ----------
def create_tables():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        roll_no TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        image_path TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# ---------- FACULTY & CLASS TABLES ----------
def create_faculty_tables():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS faculty (
        faculty_id INTEGER PRIMARY KEY AUTOINCREMENT,
        faculty_name TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS class_allocation (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        class_name TEXT NOT NULL,
        subject TEXT NOT NULL,
        faculty_name TEXT NOT NULL,
        time_slot TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# ---------- ATTENDANCE TABLE ----------
def create_attendance_table():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        class_name TEXT NOT NULL,
        roll_no TEXT NOT NULL,
        name TEXT NOT NULL,
        status TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# ---------- MAIN ----------
if __name__ == "__main__":
    create_tables()
    create_faculty_tables()
    create_attendance_table()
    print("✅ All tables created successfully")

