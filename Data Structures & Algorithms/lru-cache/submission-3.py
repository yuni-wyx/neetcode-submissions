class LRUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity
        self.cache = {}
        self.queue = deque()
        

    def get(self, key: int) -> int:

        if key not in self.cache:
            return -1
        
        self.queue.remove(key)
        self.queue.append(key)

        return self.cache[key]
        

    def put(self, key: int, value: int) -> None:

        if key not in self.cache:
            self.cache[key] = value
            self.queue.append(key)
        
        del self.cache[key]
        self.cache[key] = value
        self.queue.remove(key)
        self.queue.append(key)

        if len(self.queue) > self.capacity:
            k = self.queue.popleft()
            del self.cache[k]
        
