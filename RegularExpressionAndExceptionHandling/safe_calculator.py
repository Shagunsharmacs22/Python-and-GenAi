def safe_division(a, b):
    try:
        result = a / b
        return f"Result: {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except TypeError:
        return "Error: Invalid input type."


def main():
    print(safe_division(10, "a"))
    print(safe_division(10, 0))
    print(safe_division(10, 2))


if __name__ == "__main__":
    main()
