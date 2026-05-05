def read_or_create_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print("File content:")
        print(content)
    except FileNotFoundError:
        print("File not found. Creating a new file...")
        with open(filename, "w", encoding="utf-8") as file:
            file.write("New file created.")


def main():
    read_or_create_file("config.txt")


if __name__ == "__main__":
    main()
