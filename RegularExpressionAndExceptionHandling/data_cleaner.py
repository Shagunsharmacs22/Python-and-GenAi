import re


def clean_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        cleaned_text = re.sub(r"[^a-zA-Z0-9: ]", "", text)
        print(f"Cleaned Data: {cleaned_text}")
    except (FileNotFoundError, OSError):
        print("Unable to read the file. Skipping cleanup.")


def main():
    sample_file = "raw_data.txt"

    with open(sample_file, "w", encoding="utf-8") as file:
        file.write("Na#me: A$le%x")

    clean_data(sample_file)


if __name__ == "__main__":
    main()
