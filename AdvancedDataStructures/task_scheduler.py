import heapq


class TaskScheduler:
    def __init__(self):
        self._tasks = []

    def add_task(self, priority, task_name):
        heapq.heappush(self._tasks, (priority, task_name))

    def process_next(self):
        if not self._tasks:
            return "No tasks available"

        _, task_name = heapq.heappop(self._tasks)
        return f"Processing: {task_name}"


def main():
    scheduler = TaskScheduler()
    tasks = [(2, "Low"), (1, "High"), (3, "Medium")]

    for priority, name in tasks:
        scheduler.add_task(priority, name)

    print(scheduler.process_next())


if __name__ == "__main__":
    main()
