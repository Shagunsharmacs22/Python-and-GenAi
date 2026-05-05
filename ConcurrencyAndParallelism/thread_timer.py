import threading
import time


def print_status(message, interval, repeat):
    for _ in range(repeat):
        print(message)
        time.sleep(interval)


def main():
    timer_thread = threading.Thread(
        target=print_status,
        args=("System alive...", 2, 3),
    )
    timer_thread.start()
    timer_thread.join()


if __name__ == "__main__":
    main()
