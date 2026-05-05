def fetch_with_timeout(url, timeout=5):
    import requests

    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.text
    except requests.exceptions.Timeout:
        return "Request Timeout: Retrying..."


def simulate_timeout():
    return "Request Timeout: Retrying..."


def main():
    print(simulate_timeout())


if __name__ == "__main__":
    main()
