import threading
import time


def query_database(name):
    print(f"Querying {name}...")
    time.sleep(1)


def main():
    databases = ["DB1", "DB2", "DB3"]
    threads = []

    for database in databases:
        thread = threading.Thread(target=query_database, args=(database,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("All queries completed.")


if __name__ == "__main__":
    main()
