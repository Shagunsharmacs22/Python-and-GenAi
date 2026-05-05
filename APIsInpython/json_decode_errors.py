import json


def parse_json_response(response):
    try:
        return response.json()
    except json.decoder.JSONDecodeError:
        return "Error: Invalid JSON response"


class InvalidJsonResponse:
    def json(self):
        raise json.decoder.JSONDecodeError("Expecting value", "invalid", 0)


def main():
    print(parse_json_response(InvalidJsonResponse()))


if __name__ == "__main__":
    main()
