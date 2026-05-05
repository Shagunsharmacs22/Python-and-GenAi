def find_common_items(list_a, list_b):
    return set(list_a) & set(list_b)


def main():
    a = {"Laptop", "Mouse"}
    b = {"Mouse", "Keyboard"}

    common_items = find_common_items(a, b)
    print(common_items)


if __name__ == "__main__":
    main()
