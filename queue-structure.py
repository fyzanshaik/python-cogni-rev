# Queue Implementation (FIFO - First In First Out)
# Elements are added at the rear and removed from the front
# Time: Enqueue O(1), Dequeue O(1), Peek O(1)
# Space: O(n)
# jo pehle gaya woh pehle bahar aaya
class Queue:
    def __init__(self, capacity=None):
        self.items = []
        self.capacity = capacity
        self.front = 0  # Index of front element
        self.rear = -1  # Index of rear element
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        if self.capacity is None:
            return False
        return self.size == self.capacity

    def get_size(self):
        return self.size

    # Add element to rear - O(1)
    def enqueue(self, data):
        if self.is_full():
            raise Exception("Queue is full")

        self.items.append(data)
        self.rear += 1
        self.size += 1

    # Remove element from front - O(1)
    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty")

        data = self.items[self.front]
        self.front += 1
        self.size -= 1

        # Reset pointers when queue becomes empty
        if self.is_empty():
            self.front = 0
            self.rear = -1
            self.items = []

        return data

    # Peek at front element without removing - O(1)
    def peek(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items[self.front]

    # Display queue contents
    def display(self):
        if self.is_empty():
            return "Queue is empty"

        active_items = self.items[self.front:self.rear + 1]
        return f"Front -> {' '.join(map(str, active_items))} <- Rear"

    # Convert to Python list
    def to_list(self):
        if self.is_empty():
            return []
        return self.items[self.front:self.rear + 1]

# Alternative implementation using collections.deque for better performance
from collections import deque

class OptimizedQueue:
    def __init__(self, capacity=None):
        self.items = deque()
        self.capacity = capacity

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        if self.capacity is None:
            return False
        return len(self.items) == self.capacity

    def get_size(self):
        return len(self.items)

    def enqueue(self, data):
        if self.is_full():
            raise Exception("Queue is full")
        self.items.append(data)

    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items.popleft()

    def peek(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items[0]

    def display(self):
        if self.is_empty():
            return "Queue is empty"
        return f"Front -> {' '.join(map(str, self.items))} <- Rear"

    def to_list(self):
        return list(self.items)

# Test both implementations
if __name__ == "__main__":
    print("=== Basic Queue Implementation ===")
    q = Queue(capacity=5)

    # Test enqueue
    for i in range(1, 4):
        q.enqueue(i)
        print(f"Enqueued {i}: {q.display()}")

    # Test peek
    print(f"Front element: {q.peek()}")

    # Test dequeue
    while not q.is_empty():
        dequeued = q.dequeue()
        print(f"Dequeued {dequeued}: {q.display()}")

    print(f"Queue size: {q.get_size()}")

    print("\n=== Optimized Queue Implementation ===")
    opt_q = OptimizedQueue()

    # Test with strings
    items = ["A", "B", "C", "D"]
    for item in items:
        opt_q.enqueue(item)
        print(f"Enqueued {item}: {opt_q.display()}")

    print(f"Queue as list: {opt_q.to_list()}")

    # Dequeue some items
    for _ in range(2):
        dequeued = opt_q.dequeue()
        print(f"Dequeued {dequeued}: {opt_q.display()}")

    # Test capacity limit
    print("\n=== Testing Capacity Limit ===")
    limited_q = Queue(capacity=3)
    try:
        for i in range(5):
            limited_q.enqueue(i)
            print(f"Enqueued {i}")
    except Exception as e:
        print(f"Error: {e}")

    print(f"Final queue: {limited_q.display()}")
