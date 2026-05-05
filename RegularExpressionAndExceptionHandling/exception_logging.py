def log_exception():
    try:
        int("abc")
    except Exception as error:
        with open("error.log", "a", encoding="utf-8") as file:
            file.write(f"{type(error).__name__}: {error}\n")
        print("Exception logged to error.log")


def main():
    log_exception()


if __name__ == "__main__":
    main()
