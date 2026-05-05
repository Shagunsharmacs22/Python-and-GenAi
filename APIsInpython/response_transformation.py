def flatten_json(data):
    flat_data = {}

    for key, value in data.items():
        if isinstance(value, dict):
            flat_data.update(flatten_json(value))
        else:
            flat_data[key] = value

    return flat_data


def main():
    nested_data = {"user": {"name": "Alex", "id": 1}}
    print(flatten_json(nested_data))


if __name__ == "__main__":
    main()
