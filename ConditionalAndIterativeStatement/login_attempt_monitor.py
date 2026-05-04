max_attempts = 3

for attempt_count in range(1, max_attempts + 1):
    print(f"Login attempt {attempt_count} failed")

if attempt_count == max_attempts:
    print("Account Locked")
