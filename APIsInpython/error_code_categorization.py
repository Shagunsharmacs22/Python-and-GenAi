def categorize_status_codes(status_codes):
    messages = []

    for code in status_codes:
        if 400 <= code < 500:
            messages.append(f"Client Error: {code}")
        elif 500 <= code < 600:
            messages.append(f"Server Error: {code}")

    return messages


def main():
    status_codes = [200, 401, 500]
    for message in categorize_status_codes(status_codes):
        print(message)


if __name__ == "__main__":
    main()
