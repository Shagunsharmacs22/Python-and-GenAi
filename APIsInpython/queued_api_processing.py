import queue
import threading
import time


def process_requests(request_queue, results):
    while not request_queue.empty():
        request_name = request_queue.get()
        results.append(request_name)
        time.sleep(0.1)
        request_queue.task_done()


def main():
    request_queue = queue.Queue()
    results = []

    for request_name in ["Req1", "Req2", "Req3"]:
        request_queue.put(request_name)

    worker = threading.Thread(target=process_requests, args=(request_queue, results))
    worker.start()
    worker.join()

    print("Processed: " + " -> ".join(results))


if __name__ == "__main__":
    main()
