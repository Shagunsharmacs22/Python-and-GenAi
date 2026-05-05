import time


class RateLimiter:
    def __init__(self, limit, window_seconds):
        self.limit = limit
        self.window_seconds = window_seconds
        self.requests = {}

    def allow_request(self, client_id):
        current_time = time.time()
        timestamps = self.requests.get(client_id, [])
        timestamps = [
            stamp for stamp in timestamps
            if current_time - stamp < self.window_seconds
        ]

        if len(timestamps) >= self.limit:
            self.requests[client_id] = timestamps
            return "Rate Limit Exceeded"

        timestamps.append(current_time)
        self.requests[client_id] = timestamps
        return "Request Allowed"


def main():
    limiter = RateLimiter(100, 60)
    client_id = "alex"

    result = "Request Allowed"
    for _ in range(101):
        result = limiter.allow_request(client_id)

    print(result)


if __name__ == "__main__":
    main()
