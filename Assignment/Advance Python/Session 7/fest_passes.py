# Base Class
class FestPass:
    def __init__(self, holder_name):
        self.holder_name = holder_name
    def price(self):
        return 500
    def perks(self):
        return "General festival entry"
    def group_price(self, count=1, discount_percent=0):
        total = self.price() * count
        discount = total * discount_percent / 100
        return total - discount
# Student Pass
class StudentPass(FestPass):
    def price(self):
        return 300

    def perks(self):
        return "Student entry with basic facilities"
# Alumni Pass
class AlumniPass(FestPass):
    def price(self):
        return 800

    def perks(self):
        return "Alumni entry with special seating"
# VIP Pass
class VIPPass(FestPass):
    def price(self):
        return 2000
    def perks(self):
        return "VIP entry with premium facilities"
# Function to print receipt
def print_receipt(pass_obj):
    print("\nHolder Name:", pass_obj.holder_name)
    print("Price: ₹", pass_obj.price())
    print("Perks:", pass_obj.perks())
# Task 1: Test all pass types
print("===== TASK 1: PASS DETAILS =====")
p1 = FestPass("Rahul")
p2 = StudentPass("Amit")
p3 = AlumniPass("Raj")
p4 = VIPPass("Om")
print_receipt(p1)
print_receipt(p2)
print_receipt(p3)
print_receipt(p4)
# Task 2: List of 8 passes
print("\n===== TASK 2: ALL RECEIPTS =====")
passes = [
    StudentPass("Aman"),
    StudentPass("Karan"),
    StudentPass("Mehul"),
    AlumniPass("Jay"),
    AlumniPass("Dev"),
    VIPPass("Ravi"),
    FestPass("Nikhil"),
    FestPass("Harsh")
]
total = 0
for pass_obj in passes:
    print_receipt(pass_obj)
    total += pass_obj.price()
print("\nTotal Amount: ₹", total)
# Task 3: Group Price Testing
print("\n===== TASK 3: GROUP PRICING =====")
student = StudentPass("Student")
alumni = AlumniPass("Alumni")
print("Student group_price(): ₹", student.group_price())
print("Student group_price(4): ₹", student.group_price(4))
print("Student group_price(4, 10): ₹", student.group_price(4, 10))
print("Alumni group_price(2, 25): ₹", alumni.group_price(2, 25))
# Task 4: Registration Menu
print("\n===== FEST REGISTRATION MENU =====")
pass_types = {
    "G": FestPass,
    "S": StudentPass,
    "A": AlumniPass,
    "V": VIPPass
}
registrations = []
while True:
    print("\n1. Register Pass")
    print("2. Finish Registration")
    choice = input("Enter choice: ")
    if choice == "1":
        name = input("Enter holder name: ")
        print("\nG - General (₹500)")
        print("S - Student (₹300)")
        print("A - Alumni (₹800)")
        print("V - VIP (₹2000)")
        pass_type = input("Enter pass type: ").upper()
        if pass_type not in pass_types:
            print("Invalid pass type!")
            continue
        try:
            count = int(input("Enter number of passes: "))
            discount = float(input("Enter discount percentage: "))
            if count <= 0 or discount < 0 or discount > 100:
                print("Invalid count or discount!")
                continue
        except ValueError:
            print("Please enter valid numbers!")
            continue
        pass_class = pass_types[pass_type]
        pass_obj = pass_class(name)
        amount = pass_obj.group_price(count, discount)
        registrations.append({
            "holder": name,
            "type": pass_type,
            "count": count,
            "amount": amount
        })
        print("Registration successful!")
        print("Total Amount: ₹", amount)
    elif choice == "2":
        break
    else:
        print("Invalid choice!")
# Final Per-Type Report
print("\n===== FINAL REGISTRATION REPORT =====")
type_totals = {
    "G": 0,
    "S": 0,
    "A": 0,
    "V": 0
}
grand_total = 0
for registration in registrations:
    pass_type = registration["type"]
    amount = registration["amount"]
    type_totals[pass_type] += amount
    grand_total += amount
print("\nGeneral Total: ₹", type_totals["G"])
print("Student Total: ₹", type_totals["S"])
print("Alumni Total: ₹", type_totals["A"])
print("VIP Total: ₹", type_totals["V"])
print("\nGrand Total: ₹", grand_total)
