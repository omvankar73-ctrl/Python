from format_checker import is_valid_pin, find_mobile
def clean_contacts():
    with open("contacts.txt", "r") as source:
        lines = source.readlines()
    with open("valid_contacts.txt", "w") as valid_file, \
            open("rejected_contacts.txt", "w") as rejected_file:
        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) != 3:
                rejected_file.write(
                    line + " | Reason: Incorrect number of fields\n"
                )
                continue
            name, mobile, pin = [field.strip() for field in parts]
            reasons = []
            # The mobile is valid only if the complete field matches.
            if find_mobile(mobile) != mobile:
                reasons.append("Invalid mobile number")
            if not is_valid_pin(pin):
                reasons.append("Invalid PIN code")
            if reasons:
                rejected_file.write(
                    line + " | Reason: " + ", ".join(reasons) + "\n"
                )
            else:
                valid_file.write(line + "\n")
if __name__ == "__main__":
    clean_contacts()
    print("Contact cleaning completed!")
    print("Check valid_contacts.txt and rejected_contacts.txt")
