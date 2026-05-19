import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="student_db"
    )

def add_marks():
    roll = input("Roll Number: ")
    subject = input("Subject: ")
    ca = int(input("CA Marks (out of 20): "))
    mid = int(input("Mid Term Marks (out of 30): "))
    final = int(input("Final Exam Marks (out of 50): "))
    
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO marks (roll_no, subject, ca, mid_term, final_exam) VALUES (%s, %s, %s, %s, %s)",
                   (roll, subject, ca, mid, final))
    conn.commit()
    print("Marks save ho gaye!")
    conn.close()

def view_result():
    roll = input("Roll Number: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT subject, ca, mid_term, final_exam FROM marks WHERE roll_no = %s", (roll,))
    records = cursor.fetchall()
    
    if len(records) == 0:
        print("Koi marks nahi mile!")
    else:
        print("\n--- Result Card ---")
        total_marks = 0
        for r in records:
            total = r[1] + r[2] + r[3]
            total_marks += total
            if total >= 90:
                grade = "A+"
            elif total >= 80:
                grade = "A"
            elif total >= 70:
                grade = "B"
            elif total >= 60:
                grade = "C"
            elif total >= 50:
                grade = "D"
            else:
                grade = "F (FAIL)"
            print(f"Subject: {r[0]} | CA: {r[1]} | Mid: {r[2]} | Final: {r[3]} | Total: {total}/100 | Grade: {grade}")
        
        avg = total_marks / len(records)
        print(f"\nOverall Average: {avg:.2f}%")
        if avg >= 50:
            print("✅ PASS!")
        else:
            print("❌ FAIL!")
    conn.close()

def topper_list():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.name, s.roll_no, 
               SUM(m.ca + m.mid_term + m.final_exam) as total
        FROM students s
        JOIN marks m ON s.roll_no = m.roll_no
        GROUP BY s.roll_no, s.name
        ORDER BY total DESC
        LIMIT 5
    """)
    records = cursor.fetchall()
    
    print("\n--- Top 5 Students ---")
    for i, r in enumerate(records, 1):
        print(f"{i}. {r[0]} (Roll: {r[1]}) - Total: {r[2]}")
    conn.close()

while True:
    print("\n===== Marks Module =====")
    print("1. Marks Add karo")
    print("2. Result Dekho")
    print("3. Topper List")
    print("4. Exit")
    
    choice = input("Option chuno (1-4): ")
    
    if choice == "1":
        add_marks()
    elif choice == "2":
        view_result()
    elif choice == "3":
        topper_list()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Galat option!")