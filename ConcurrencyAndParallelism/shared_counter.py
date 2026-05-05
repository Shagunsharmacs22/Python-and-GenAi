import threading


counter = 0
lock = threading.Lock()


def increment_counter(times):
    global counter
    for _ in range(times):
        with lock:
            counter += 1


def main():
    threads = []
    thread_count = 5
    increments_per_thread = 1000

    for _ in range(thread_count):
        thread = threading.Thread(target=increment_counter, args=(increments_per_thread,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print(f"Final counter: {counter}")


if __name__ == "__main__":
    main()
