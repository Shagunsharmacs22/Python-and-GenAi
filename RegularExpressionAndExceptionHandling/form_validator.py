import re


def validate_form(name, email, phone):
    name_pattern = r"^[A-Za-z ]+$"
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    phone_pattern = r"^\d{10}$"

    try:
        if not name or not email or not phone:
            raise ValueError("Missing input value.")
        if not re.match(name_pattern, name):
            raise ValueError("Invalid name.")
        if not re.match(email_pattern, email):
            raise ValueError("Invalid email.")
        if not re.match(phone_pattern, phone):
            raise ValueError("Invalid phone number.")
        return "Valid inputs."
    except ValueError as error:
        return f"Error: {error}"


def main():
    print(validate_form("Alex", "alex@corp.com", "9876543210"))


if __name__ == "__main__":
    main()
