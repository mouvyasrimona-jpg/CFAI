import sqlite3

# Create database
conn = sqlite3.connect("interview_scheduler.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS slots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    time TEXT,
    interviewer TEXT,
    status TEXT DEFAULT 'Available'
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidate_name TEXT,
    slot_id INTEGER,
    FOREIGN KEY(slot_id) REFERENCES slots(id)
)
""")

conn.commit()

# Add interview slot
def add_slot():
    date = input("Enter Date (DD-MM-YYYY): ")
    time = input("Enter Time (HH:MM): ")
    interviewer = input("Enter Interviewer Name: ")

    cursor.execute(
        "INSERT INTO slots(date, time, interviewer) VALUES (?, ?, ?)",
        (date, time, interviewer)
    )
    conn.commit()
    print("Slot Added Successfully!\n")

# View available slots
def view_slots():
    cursor.execute("SELECT * FROM slots WHERE status='Available'")
    rows = cursor.fetchall()

    print("\nAvailable Interview Slots:")
    for row in rows:
        print(f"Slot ID: {row[0]}, Date: {row[1]}, Time: {row[2]}, Interviewer: {row[3]}")
    print()

# Book slot
def book_slot():
    candidate = input("Enter Candidate Name: ")
    view_slots()

    slot_id = int(input("Enter Slot ID to Book: "))

    cursor.execute(
        "SELECT status FROM slots WHERE id=?",
        (slot_id,)
    )
    result = cursor.fetchone()

    if result and result[0] == "Available":
        cursor.execute(
            "INSERT INTO bookings(candidate_name, slot_id) VALUES (?, ?)",
            (candidate, slot_id)
        )

        cursor.execute(
            "UPDATE slots SET status='Booked' WHERE id=?",
            (slot_id,)
        )

        conn.commit()
        print("Interview Slot Booked Successfully!\n")
    else:
        print("Slot not available!\n")

# View bookings
def view_bookings():
    cursor.execute("""
    SELECT b.id, b.candidate_name, s.date, s.time, s.interviewer
    FROM bookings b
    JOIN slots s ON b.slot_id = s.id
    """)

    rows = cursor.fetchall()

    print("\nScheduled Interviews:")
    for row in rows:
        print(f"Booking ID: {row[0]}, Candidate: {row[1]}, Date: {row[2]}, Time: {row[3]}, Interviewer: {row[4]}")
    print()

# Main Menu
while True:
    print("===== Automated Interview Slot Scheduler =====")
    print("1. Add Interview Slot")
    print("2. View Available Slots")
    print("3. Book Interview Slot")
    print("4. View Scheduled Interviews")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_slot()
    elif choice == "2":
        view_slots()
    elif choice == "3":
        book_slot()
    elif choice == "4":
        view_bookings()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!\n")

conn.close()