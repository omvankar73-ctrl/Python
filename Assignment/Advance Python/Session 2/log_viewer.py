
file = open("issue_log.txt", "r")
line_index = []
line_number = 1
print("\n========== LIBRARY ISSUE LOG ==========\n")
while True:
    position = file.tell()
    # Read one line
    line = file.readline()
    # Stop when end of file is reached
    if line == "":
        break
    # Save line number and file position
    line_index.append((line_number, position))
    # Print line with line number
    print(line_number, line.strip())
    line_number += 1
file.close()
print("\nLine Index:")
print(line_index)
while True:
    print("\n========== MENU ==========")
    print("A. Show All Entries")
    print("J. Jump to a Line")
    print("R. Show Last 3 Entries")
    print("Q. Quit")
    choice = input("\nEnter your choice: ").upper()
    
    if choice == "A":
        file = open("issue_log.txt", "r")
        print("\n========== ALL ENTRIES ==========")
        while True:
            line = file.readline()
            if line == "":
                break
            print(line.strip())
        file.close()
   
    elif choice == "J":
        try:
            number = int(input("Enter line number: "))
            if number < 1 or number > len(line_index):
                print("No such line")
            else:
                file = open("issue_log.txt", "r")
                # Get saved position from line_index
                position = line_index[number - 1][1]
                # Jump directly to that position
                file.seek(position)
                # Read and print requested line
                line = file.readline()
                print("\nLine", number, ":", line.strip())
                file.close()
        except ValueError:
            print("Please enter a valid number")
    
    elif choice == "R":
        file = open("issue_log.txt", "r")
        print("\n========== LAST 3 ENTRIES ==========")
        # Get last three line positions
        last_entries = line_index[-3:]
        if len(last_entries) > 0:
            # Get position of third-last available entry
            position = last_entries[0][1]
            # Jump to that position
            file.seek(position)
            # Read remaining lines
            while True:
                line = file.readline()
                if line == "":
                    break
                print(line.strip())
        else:
            print("No entries found")
        file.close()
    elif choice == "Q":
        print("Thank you for using Library Log Viewer!")
        break
    else:
        print("Invalid choice. Please try again.")