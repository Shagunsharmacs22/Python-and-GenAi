connection_successful = False

for attempt_count in range(1, 4):
    print(f"Connection attempt {attempt_count}")

    if attempt_count == 2:
        connection_successful = True
        print("Database connection successful")
        break

    print("Connection failed, retrying...")

if not connection_successful:
    print("All connection attempts failed")
