import re


def extract_urls(text):
    return re.findall(r"https?://\S+", text)


def main():
    text = "Visit https://google.com and http://github.com"
    print(extract_urls(text))


if __name__ == "__main__":
    main()
