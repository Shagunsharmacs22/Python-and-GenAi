def fetch_data(url):
    import requests

    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()


def parse_response(response):
    return response.json()


class MockResponse:
    def json(self):
        return {"user": "Alex", "role": "Admin"}


def main():
    response = MockResponse()
    print(parse_response(response))


if __name__ == "__main__":
    main()
