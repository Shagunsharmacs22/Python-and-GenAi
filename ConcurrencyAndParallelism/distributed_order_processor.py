from multiprocessing import Process, Queue


def worker(order_queue):
    while not order_queue.empty():
        order = order_queue.get()
        print(f"Processed {order}")


def main():
    orders = ["Order1", "Order2", "Order3"]
    order_queue = Queue()

    for order in orders:
        order_queue.put(order)

    workers = [Process(target=worker, args=(order_queue,)) for _ in range(2)]

    for process in workers:
        process.start()

    for process in workers:
        process.join()


if __name__ == "__main__":
    main()
