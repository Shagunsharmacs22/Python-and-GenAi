import time


def fetch_with_retry(request_func, max_retries=3):
    for attempt in range(max_retries):
        try:
            request_func()
            return f"Success after {attempt + 1} attempts"
        except Exception:
            if attempt == max_retries - 1:
                return "Request failed after maximum retries"
            time.sleep(2**attempt)


def main():
    state = {"calls": 0}

    def flaky_request():
        state["calls"] += 1
        if state["calls"] < 3:
            raise RuntimeError("Temporary API failure")

    print(fetch_with_retry(flaky_request))


if __name__ == "__main__":
    main()
