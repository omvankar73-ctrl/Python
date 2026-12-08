from hardware_shop import new_bill_number
bill_numbers = []
for i in range(20):
    number = new_bill_number()
    print(number)
    bill_numbers.append(number)
# Check duplicates
if len(bill_numbers) == len(set(bill_numbers)):
    print("Duplicates: 0")
else:
    print("Duplicates found")