def merge_inventories(inventory1, inventory2):
    all_keys = set(inventory1) | set(inventory2)
    return {
        key: inventory1.get(key, 0) + inventory2.get(key, 0)
        for key in all_keys
    }


def main():
    supplier1 = {"A": 5, "B": 10}
    supplier2 = {"A": 3, "C": 8}

    merged_inventory = merge_inventories(supplier1, supplier2)
    print(merged_inventory)


if __name__ == "__main__":
    main()
