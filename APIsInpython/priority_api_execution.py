import queue


def schedule_requests(requests_list):
    priority_queue = queue.PriorityQueue()

    for item in requests_list:
        priority_queue.put(item)

    order = []
    while not priority_queue.empty():
        _, endpoint = priority_queue.get()
        order.append(endpoint)

    return order


def main():
    requests_list = [(1, "/critical"), (3, "/low"), (2, "/medium")]
    order = schedule_requests(requests_list)
    print("Execution: " + " -> ".join(order))


if __name__ == "__main__":
    main()
