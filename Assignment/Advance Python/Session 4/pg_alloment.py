# Room capacity dictionary
rooms = {
    "R101": 2,
    "R102": 3,
    "R103": 2,
    "R104": 3,
    "R105": 2,
    "R106": 3
}
# Dictionary to store students in each room
students = {
    "R101": [],
    "R102": [],
    "R103": [],
    "R104": [],
    "R105": [],
    "R106": []
}
# User-defined exceptions
class InvalidRoomError(Exception):
    pass

class RoomFullError(Exception):
    pass

class DuplicateStudentError(Exception):
    pass

class StudentNotFoundError(Exception):
    pass
# Function to allot room
def allot(student_name, room_no):
    if room_no not in rooms:
        raise InvalidRoomError("Room does not exist!")
    for room in students:
        if student_name in students[room]:
            raise DuplicateStudentError(
                "Student already has a room!"
            )
    if len(students[room_no]) >= rooms[room_no]:
        raise RoomFullError("Room is already full!")
    students[room_no].append(student_name)
    return f"{student_name} successfully allotted to {room_no}"

# Function to vacate room
def vacate(student_name):
    for room in students:
        if student_name in students[room]:
            students[room].remove(student_name)

            return f"{student_name} successfully vacated {room}"

    raise StudentNotFoundError(
        "Student not found in any room!"
    )
# Initial testing with 4 students
print("----- Initial Allotment -----")
print(allot("Rahul", "R101"))
print(allot("Amit", "R101"))
print(allot("Priya", "R102"))
print(allot("Neha", "R102"))
# Menu loop
while True:
    print("\n===== PG ROOM ALLOTMENT =====")
    print("1. Allot Room")
    print("2. Vacate Room")
    print("3. Display Rooms")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter student name: ")
        room_no = input("Enter room number: ")
        try:
            message = allot(name, room_no)
            print(message)
        except InvalidRoomError as e:
            print(e)

        except RoomFullError as e:
            print(e)

        except DuplicateStudentError as e:
            print(e)
    elif choice == "2":
        name = input("Enter student name to vacate: ")
        try:
            message = vacate(name)
            print(message)
        except StudentNotFoundError as e:
            print(e)
    elif choice == "3":
        print("\n----- Room Details -----")
        for room in rooms:
            print(
                room,
                "Capacity:", rooms[room],
                "Students:", students[room]
            )
    elif choice == "4":

        print("Thank you!")
        break
    else:
        print("Invalid choice! Try again.")