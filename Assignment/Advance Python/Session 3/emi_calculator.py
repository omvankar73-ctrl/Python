def calculate_emi(principal, annual_rate, months):
    r = annual_rate / 12 / 100
    n = months
    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)
    total_payable = emi * months
    total_interest = total_payable - principal
    return emi, total_payable, total_interest
# Part 1 and 2: Safe user input
while True:
    try:
        principal = float(input("Enter loan amount: "))
        annual_rate = float(input("Enter annual interest rate: "))
        months = int(input("Enter loan duration in months: "))
        break
    except ValueError:
        print("Invalid input! Please enter valid numbers. Try again.")
try:
    emi, total, interest = calculate_emi(
        principal, annual_rate, months
    )
    print("\n----- EMI DETAILS -----")
    print(f"Monthly EMI: Rs. {emi:.2f}")
    print(f"Total Payable: Rs. {total:.2f}")
    print(f"Total Interest: Rs. {interest:.2f}")
except ZeroDivisionError:
    print("Error: Interest rate cannot be zero.")
# Part 3 and 4: Batch processing
while True:
    filename = input("\nEnter batch file name: ")
    try:
        file = open(filename, "r")
        break
    except FileNotFoundError:
        print("File not found! Please enter the correct file name.")

report = open("emi_report.txt", "w")
for line in file:
    try:
        data = line.strip().split(",")
        name = data[0]
        principal = float(data[1])
        annual_rate = float(data[2])
        months = int(data[3])
        emi, total, interest = calculate_emi(
            principal, annual_rate, months
        )
        result = (
            f"{name}: EMI = Rs. {emi:.2f}, "
            f"Total Payable = Rs. {total:.2f}, "
            f"Total Interest = Rs. {interest:.2f}"
        )
        print(result)
        report.write(result + "\n")
    except ValueError:
        result = f"Invalid number in record: {line.strip()}"
        print(result)
        report.write(result + "\n")
    except ZeroDivisionError:
        result = f"Zero interest rate error: {line.strip()}"
        print(result)
        report.write(result + "\n")
    except IndexError:
        result = f"Missing field in record: {line.strip()}"
        print(result)
        report.write(result + "\n")
file.close()
report.close()
print("\nReport generated successfully!")