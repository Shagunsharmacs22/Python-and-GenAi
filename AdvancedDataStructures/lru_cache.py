from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def access(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)
            self.cache[key] = True

    def current_cache(self):
        return list(self.cache.keys())


def main():
    cache = LRUCache(3)
    operations = ["A", "B", "C", "A", "D"]

    for item in operations:
        cache.access(item)

    print(f"Cache: {cache.current_cache()}")


if __name__ == "__main__":
    main()
