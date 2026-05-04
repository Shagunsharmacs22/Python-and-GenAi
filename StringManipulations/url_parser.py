from urllib.parse import urlparse


def parse_url(url):
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    path = parsed_url.path if parsed_url.path else "/"
    return base_url, path


url = input("Enter URL: ")
base_url, path = parse_url(url)

print(f'Base URL: "{base_url}"')
print(f'Path: "{path}"')
