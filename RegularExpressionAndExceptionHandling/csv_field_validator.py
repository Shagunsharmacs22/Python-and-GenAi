import re


def validate_emails(emails):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    for email in emails:
        try:
            if not isinstance(email, str):
                raise TypeError("Email must be a string.")

            if re.match(pattern, email):
                print(f"Valid: {email}")
            else:
                print(f"Invalid: {email}")
        except Exception as error:
            print(f"Error processing {email}: {error}")


def main():
    emails = ["alex@corp.com", "wrong.email@"]
    validate_emails(emails)


if __name__ == "__main__":
    main()
