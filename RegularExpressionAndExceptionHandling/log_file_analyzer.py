import re


def analyze_logs(lines):
    pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - (\d{1,3}(?:\.\d{1,3}){3})"

    for line in lines:
        try:
            match = re.search(pattern, line)
            if not match:
                raise ValueError("Corrupted log entry.")

            timestamp, ip_address = match.groups()
            print(f"Timestamp: {timestamp} | IP: {ip_address}")
        except ValueError:
            continue


def main():
    log_lines = [
        "2025-01-01 10:30:00 - 192.168.0.10",
        "Invalid data line",
        "2025-01-02 11:00:00 - 10.0.0.5",
    ]
    analyze_logs(log_lines)


if __name__ == "__main__":
    main()
