import pymysql
conn = pymysql.connect(
    host="localhost",
    user="root",
    password=""
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS tuition_fee_db")
conn.close()

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="tuition_fee_db"
)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    class_name VARCHAR(50),
    monthly_fee DECIMAL(10,2)
)
""")
conn.commit()
print("Table ready")

def add_student(name, class_name, monthly_fee):
    query = """
    INSERT INTO students (name, class_name, monthly_fee)
    VALUES (%s, %s, %s)
    """
    cursor.execute(query, (name, class_name, monthly_fee))
    conn.commit()
    print("Student added successfully")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if not rows:
        print("No students found")
        return
    print("\n{:<5} {:<20} {:<15} {:<12}".format(
        "ID", "Name", "Class", "Monthly Fee"
    ))
    print("-" * 55)
    for row in rows:
        print("{:<5} {:<20} {:<15} ₹{:<12}".format(
            row[0], row[1], row[2], row[3]
        ))

def search_by_class(class_name):
    query = "SELECT * FROM students WHERE class_name = %s"
    cursor.execute(query, (class_name,))
    rows = cursor.fetchall()
    if not rows:
        print("No students found")
        return
    print("\n{:<5} {:<20} {:<15} {:<12}".format(
        "ID", "Name", "Class", "Monthly Fee"
    ))
    print("-" * 55)
    for row in rows:
        print("{:<5} {:<20} {:<15} ₹{:<12}".format(
            row[0], row[1], row[2], row[3]
        ))
def update_fee(student_id, new_fee):
    query = "UPDATE students SET monthly_fee = %s WHERE id = %s"
    cursor.execute(query, (new_fee, student_id))
    conn.commit()
    if cursor.rowcount == 0:
        print("No such student")
    else:
        print("Fee updated successfully")
def delete_student(student_id):
    query = "DELETE FROM students WHERE id = %s"
    cursor.execute(query, (student_id,))
    conn.commit()
    if cursor.rowcount == 0:
        print("No such student")
    else:
        print("Student deleted successfully")
while True:
    print("\n========== TUITION FEE TRACKER ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search by Class")
    print("4. Update Fee")
    print("5. Delete Student")
    print("0. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter student name: ")
        class_name = input("Enter class: ")
        monthly_fee = float(input("Enter monthly fee: "))
        add_student(name, class_name, monthly_fee)
    elif choice == "2":
        view_students()
    elif choice == "3":
        class_name = input("Enter class name: ")
        search_by_class(class_name)
    elif choice == "4":
        student_id = int(input("Enter student ID: "))
        new_fee = float(input("Enter new monthly fee: "))
        update_fee(student_id, new_fee)
    elif choice == "5":
        student_id = int(input("Enter student ID: "))
        delete_student(student_id)
    elif choice == "0":
        print("Thank you for using Tuition Fee Tracker!")
        break
    else:
        print("Invalid choice. Please try again.")
cursor.close()
conn.close()
