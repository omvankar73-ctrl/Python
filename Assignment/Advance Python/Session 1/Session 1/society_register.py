def add_payment():
    f = open("payments.txt", "a")
    n = int(input("How many payments do you want to add? "))
    for i in range(n):
        print("\nEnter Payment Details")
        flat = input("Enter flat number: ")
        owner = input("Enter owner name: ")
        month = input("Enter month: ")
        amount = input("Enter maintenance amount: ")
        f.write(flat + "|" + owner + "|" + month + "|" + amount + "\n")
    f.close()
    print("\nPayment added successfully!")

def view_all():
    f = open("payments.txt", "r")
    text = f.read()
    f.close()
    lines = text.split("\n")
    total = 0
    print("\n" + "-" * 65)
    print(f"{'Flat':<12}{'Owner':<20}{'Month':<12}{'Amount (₹)':>15}")
    print("-" * 65)
    for line in lines:
        if line != "":
            data = line.split("|")
            flat = data[0]
            owner = data[1]
            month = data[2]
            amount = int(data[3])
            total = total + amount
            print(f"{flat:<12}{owner:<20}{month:<12}{amount:>15}")
    print("-" * 65)
    print(f"{'Total Collected:':<44} ₹{total:>10}")
    print("-" * 65)

def write_summary():
    f = open("payments.txt", "r", encoding="utf-8")
    text = f.read()
    f.close()
    lines = text.split("\n")
    monthly_total = {}
    for line in lines:
        if line != "":
            data = line.split("|")
            month = data[2]
            amount = int(data[3])
            if month in monthly_total:
                monthly_total[month] = monthly_total[month] + amount
            else:
                monthly_total[month] = amount

    f = open("summary.txt", "w", encoding="utf-8")
    for month, total in monthly_total.items():
        f.write(month + ": ₹" + str(total) + "\n")
    f.close()
    print("\nMonthly summary created successfully!")
# Main menu loop
while True:

    print("\n========== SOCIETY MANAGEMENT SYSTEM ==========")
    print("1. Add Payment")
    print("2. View All Payments")
    print("3. Write Summary")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        add_payment()

    elif choice == "2":

        view_all()

    elif choice == "3":

        write_summary()

    elif choice == "4":

        print("\nThank you! Program exited.")
        break

    else:

        print("\nInvalid choice! Please try again.")