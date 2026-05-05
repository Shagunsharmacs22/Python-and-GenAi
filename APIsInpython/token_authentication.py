def fetch_with_token(url, token):
    import requests

    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers, timeout=5)
    response.raise_for_status()
    return response.text


def main():
    token = "abc123"
    headers = {"Authorization": f"Bearer {token}"}
    if headers["Authorization"] == "Bearer abc123":
        print("Request Authorized")


if __name__ == "__main__":
    main()
