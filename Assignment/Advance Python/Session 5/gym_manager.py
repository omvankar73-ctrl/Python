class Member:
    def __init__(self, name, plan, months):
        self.name = name
        self.plan = plan
        self.months = months
        fees = {
            "Basic": 800,
            "Standard": 1200,
            "Premium": 1800
        }
        self.fee = fees[plan]
    # Calculate total membership fee
    def total_fee(self):
        return self.fee * self.months
    # Renew membership
    def renew(self, extra_months):
        self.months += extra_months
# List to store all members
members = []
# Menu loop
while True:
    print("\n===== GYM MANAGEMENT SYSTEM =====")
    print("1. Add Member")
    print("2. Show All Members")
    print("3. Exit")
    print("4. Renew Membership")
    choice = input("Enter your choice: ")
    # Option 1: Add Member
    if choice == "1":
        name = input("Enter member name: ")
        plan = input("Enter plan (Basic/Standard/Premium): ").capitalize()
        if plan not in ["Basic", "Standard", "Premium"]:
            print("Invalid plan!")
            continue
        try:
            months = int(input("Enter months (1 to 12): "))
            if months < 1 or months > 12:
                print("Invalid months! Enter between 1 and 12.")
                continue
        except ValueError:
            print("Please enter a valid number!")
            continue
        member = Member(name, plan, months)
        members.append(member)
        print("Member added successfully!")
        print("Monthly Fee: ₹", member.fee)
    # Option 2: Show All Members
    elif choice == "2":
        if len(members) == 0:
            print("No members found.")
        else:
            total_revenue = 0

            print("\n===== MEMBER DETAILS =====")

            for member in members:
                print("\nName:", member.name)
                print("Plan:", member.plan)
                print("Monthly Fee: ₹", member.fee)
                print("Months:", member.months)
                print("Total Fee: ₹", member.total_fee())
                total_revenue += member.total_fee()
            print("\nTotal Revenue: ₹", total_revenue)
    # Option 3: Exit
    elif choice == "3":
        print("Thank you for using Gym Management System!")
        break
    # Option 4: Renew Membership
    elif choice == "4":
        name = input("Enter member name to renew: ")
        found = False
        for member in members:
            if member.name.lower() == name.lower():
                extra_months = int(input("Enter extra months: "))
                if extra_months <= 0:
                    print("Enter valid extra months!")
                    found = True
                    break
                member.renew(extra_months)
                print("Membership renewed successfully!")
                print("New Total Fee: ₹", member.total_fee())
                found = True
                break
        if found == False:
            print("Member not found")
    else:
        print("Invalid choice! Please try again.")
