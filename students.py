import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="student_db"
    )

def add_student():
    roll = input("Roll Number: ")
    name = input("Name: ")
    dept = input("Department: ")
    year = input("Year: ")
    phone = input("Phone: ")
    
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students VALUES (%s, %s, %s, %s, %s)", 
                   (roll, name, dept, year, phone))
    conn.commit()
    print("Student successfully add ho gaya!")
    conn.close()

def view_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    
    if len(students) == 0:
        print("Koi student nahi hai abhi!")
    else:
        print("\n--- All Students ---")
        for s in students:
            print(f"Roll: {s[0]} | Name: {s[1]} | Dept: {s[2]} | Year: {s[3]} | Phone: {s[4]}")
    conn.close()

def delete_student():
    roll = input("Kis student ko delete karna hai? Roll Number: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll_no = %s", (roll,))
    conn.commit()
    print("Student delete ho gaya!")
    conn.close()

while True:
    print("\n===== Student Management =====")
    print("1. Student Add karo")
    print("2. Saare Students dekho")
    print("3. Student Delete karo")
    print("4. Exit")
    
    choice = input("Option chuno (1-4): ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Galat option! 1-4 mein se chuno.")