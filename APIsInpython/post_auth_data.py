def authenticate(url, data):
    import requests

    response = requests.post(url, json=data, timeout=5)
    if response.status_code == 401:
        return f"Authentication Failed: {response.status_code}"
    response.raise_for_status()
    return "Authentication Successful"


def handle_auth_response(status_code):
    if status_code == 401:
        return f"Authentication Failed: {status_code}"
    return "Authentication Successful"


def main():
    print(handle_auth_response(401))


if __name__ == "__main__":
    main()
