class ResponseCache:
    def __init__(self):
        self.stack = []

    def cache_response(self, response):
        self.stack.append(response)

    def get_latest_response(self):
        if not self.stack:
            return None
        return self.stack.pop()


def main():
    cache = ResponseCache()
    for response in ["R1", "R2", "R3"]:
        cache.cache_response(response)

    print(f"Last Cached Response: {cache.get_latest_response()}")


if __name__ == "__main__":
    main()
