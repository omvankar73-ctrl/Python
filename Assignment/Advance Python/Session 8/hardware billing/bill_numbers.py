import random
used_numbers = []
def new_bill_number():
    while True:
        number = random.randint(1000, 9999)
        if number not in used_numbers:
            used_numbers.append(number)
            return "HW-" + str(number)