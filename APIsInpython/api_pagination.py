def fetch_all_pages(fetch_page_func):
    all_items = []
    page = 1

    while page:
        response = fetch_page_func(page)
        all_items.extend(response["data"])
        page = response["next_page"]

    return all_items


def main():
    mock_pages = {
        1: {"data": ["A", "B"], "next_page": 2},
        2: {"data": ["C", "D"], "next_page": 3},
        3: {"data": ["E"], "next_page": None},
    }

    fetch_all_pages(lambda page: mock_pages[page])
    print("Fetched all pages successfully.")


if __name__ == "__main__":
    main()
