from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def fetch_endpoint(endpoint):
    time.sleep(0.2)
    return f"Fetched {endpoint}"


def fetch_apis_in_parallel(endpoints):
    results = []
    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(fetch_endpoint, endpoint) for endpoint in endpoints]
        for future in as_completed(futures):
            results.append(future.result())
    return results


def main():
    endpoints = ["/users", "/products", "/orders"]
    fetch_apis_in_parallel(endpoints)
    print(f"Fetched {len(endpoints)} APIs in parallel.")


if __name__ == "__main__":
    main()
