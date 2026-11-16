from task1 import *
mydb = pymysql.connect(host="localhost", user="root", password="",database="python830")
mycursor = mydb.cursor()

while True:
    menu="""
    1. Insert Data
    2.update Data
    3. Delete Data
    4. Display Data
    5. Exit"""
    print(menu)
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter name: ")
        age = int(input("Enter age: "))

        query = "INSERT INTO student (name, age) VALUES (%s, %s)"
        args = (name, age)

        mycursor.execute(query, args)
        mydb.commit()
        print("Data inserted successfully.")
    if choice == 2:
        id = int(input("Enter id to update: "))
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))

        query = "UPDATE student SET name=%s, age=%s WHERE id=%s"
        args = (name, age, id)

        mycursor.execute(query, args)
        mydb.commit()
        print("Data updated successfully.")

    if choice == 3:
        id = int(input("Enter id to delete: "))

        query = "DELETE FROM student WHERE id=%s"
        args = (id)

        mycursor.execute(query, args)
        mydb.commit()
        print("Data deleted successfully.")

    if choice == 4:
        query = "SELECT * FROM student"
        mycursor.execute(query)
        result = mycursor.fetchall()
        for row in result:
            print(row)

    if choice == 5:
        break   