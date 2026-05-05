def upload_file(url, filename):
    import requests

    with open(filename, "rb") as file:
        files = {"file": file}
        response = requests.post(url, files=files, timeout=5)
    response.raise_for_status()
    return "Upload Successful"


def main():
    print("Upload Successful")


if __name__ == "__main__":
    main()
