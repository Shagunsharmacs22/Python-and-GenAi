import heapq
from itertools import count


class TicketBookingSystem:
    def __init__(self):
        self._queue = []
        self._counter = count()

    def add_customer(self, customer_name, priority):
        heapq.heappush(self._queue, (priority, next(self._counter), customer_name))

    def process_next(self):
        if not self._queue:
            return "No customers in queue"

        priority, _, customer_name = heapq.heappop(self._queue)
        return f"Processing {customer_name} (Priority {priority})"


def main():
    booking_system = TicketBookingSystem()
    booking_system.add_customer("Regular", 3)
    booking_system.add_customer("VIP", 1)

    print(booking_system.process_next())


if __name__ == "__main__":
    main()
