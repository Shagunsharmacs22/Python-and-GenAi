from concurrent.futures import ThreadPoolExecutor
import time


def fetch_resource(endpoint):
    time.sleep(0.2)
    return f"Response from {endpoint}"


def batch_process(endpoints):
    with ThreadPoolExecutor() as executor:
        return list(executor.map(fetch_resource, endpoints))


def main():
    endpoints = ["/users", "/roles", "/departments"]
    responses = batch_process(endpoints)
    print(f"Batch Completed: {len(responses)} Responses Combined")


if __name__ == "__main__":
    main()
