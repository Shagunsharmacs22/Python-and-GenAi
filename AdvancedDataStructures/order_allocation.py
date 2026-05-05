import heapq


class OrderAllocator:
    def __init__(self):
        self._orders = []

    def add_order(self, priority, timestamp, order_id):
        heapq.heappush(self._orders, (priority, timestamp, order_id))

    def get_next_order(self):
        if not self._orders:
            return None
        return heapq.heappop(self._orders)


def main():
    allocator = OrderAllocator()
    allocator.add_order(1, 1001, "Express")
    allocator.add_order(2, 1002, "Standard")

    print(allocator.get_next_order())


if __name__ == "__main__":
    main()
