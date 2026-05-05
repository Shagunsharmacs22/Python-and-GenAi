class ApiCache:
    def __init__(self):
        self.cache = {}

    def get_response(self, endpoint, fetch_func):
        if endpoint in self.cache:
            return "Response served from cache."

        self.cache[endpoint] = fetch_func(endpoint)
        return self.cache[endpoint]


def main():
    cache = ApiCache()
    fetch_func = lambda endpoint: f"Fetched fresh data from {endpoint}"

    print(cache.get_response("/users", fetch_func))
    print(cache.get_response("/users", fetch_func))


if __name__ == "__main__":
    main()
