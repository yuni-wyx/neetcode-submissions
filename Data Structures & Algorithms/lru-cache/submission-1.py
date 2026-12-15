class LRUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity
        self.cache = {}
        
    def get(self, key: int) -> int:

        if key in self.cache:
            v = self.cache.pop(key)
            self.cache[key] = v
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:

        if key not in self.cache:
            self.cache[key] = value
        
        self.cache.pop(key)
        self.cache[key] = value

        if len(self.cache) > self.capacity:
            first_key = next(iter(self.cache))
            self.cache.pop(first_key)
        
