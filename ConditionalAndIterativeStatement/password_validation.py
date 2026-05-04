correct_password = "Admin123"
max_attempts = 3
access_granted = False

for attempt_count in range(1, max_attempts + 1):
    entered_password = input("Enter password: ")

    if entered_password == correct_password:
        print("Access Granted")
        access_granted = True
        break

    print("Incorrect password")

if not access_granted:
    print("Access Denied")
