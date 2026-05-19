import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="student_db"
    )

def mark_attendance():
    roll = input("Roll Number: ")
    subject = input("Subject: ")
    date = input("Date (YYYY-MM-DD): ")
    status = input("Status (P/A): ").upper()
    
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO attendance (roll_no, date, subject, status) VALUES (%s, %s, %s, %s)",
                   (roll, date, subject, status))
    conn.commit()
    print("Attendance mark ho gayi!")
    conn.close()

def view_attendance():
    roll = input("Kis student ki attendance dekhni hai? Roll Number: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT date, subject, status FROM attendance WHERE roll_no = %s", (roll,))
    records = cursor.fetchall()
    
    if len(records) == 0:
        print("Koi attendance record nahi mila!")
    else:
        print("\n--- Attendance Records ---")
        for r in records:
            print(f"Date: {r[0]} | Subject: {r[1]} | Status: {r[2]}")
    conn.close()

def attendance_percentage():
    roll = input("Roll Number: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            COUNT(*) as total,
            SUM(status='P') as present
        FROM attendance 
        WHERE roll_no = %s
    """, (roll,))
    result = cursor.fetchone()
    
    if result[0] == 0:
        print("Koi record nahi mila!")
    else:
        total = result[0]
        present = result[1]
        percentage = (present / total) * 100
        print(f"\nTotal Classes: {total}")
        print(f"Present: {present}")
        print(f"Attendance: {percentage:.2f}%")
        if percentage < 75:
            print("⚠️  WARNING: Attendance 75% se kam hai!")
        else:
            print("✅ Attendance theek hai!")
    conn.close()

while True:
    print("\n===== Attendance Module =====")
    print("1. Attendance Mark karo")
    print("2. Attendance Dekho")
    print("3. Percentage Dekho")
    print("4. Exit")
    
    choice = input("Option chuno (1-4): ")
    
    if choice == "1":
        mark_attendance()
    elif choice == "2":
        view_attendance()
    elif choice == "3":
        attendance_percentage()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Galat option!")