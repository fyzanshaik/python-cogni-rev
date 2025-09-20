# Circular Queue Implementation
# A circular queue is a linear data structure that connects the end back to the beginning
# More efficient use of space compared to regular queue
# Time: Enqueue O(1), Dequeue O(1), Peek O(1)
# Space: O(n) but fixed size, no wasted space
#Just understand how it works no need to write code for this as it wont be asked

class CircularQueue:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def get_size(self):
        return self.size

    def get_capacity(self):
        return self.capacity

    # Add element to rear - O(1)
    def enqueue(self, data):
        if self.is_full():
            raise Exception("Circular Queue is full")

        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity

        self.queue[self.rear] = data
        self.size += 1

    # Remove element from front - O(1)
    def dequeue(self):
        if self.is_empty():
            raise Exception("Circular Queue is empty")

        data = self.queue[self.front]
        self.queue[self.front] = None  # Clear the slot

        if self.size == 1:  # Only one element
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        self.size -= 1
        return data

    # Peek at front element - O(1)
    def peek(self):
        if self.is_empty():
            raise Exception("Circular Queue is empty")
        return self.queue[self.front]

    # Peek at rear element - O(1)
    def peek_rear(self):
        if self.is_empty():
            raise Exception("Circular Queue is empty")
        return self.queue[self.rear]

    # Display queue with indices for better understanding
    def display(self):
        if self.is_empty():
            return "Circular Queue is empty"

        result = []
        current = self.front
        for _ in range(self.size):
            result.append(f"[{current}]:{self.queue[current]}")
            current = (current + 1) % self.capacity

        return f"Front({self.front}) -> {' -> '.join(result)} <- Rear({self.rear})"

    # Display the entire array (including None values)
    def display_array(self):
        array_repr = []
        for i in range(self.capacity):
            if i == self.front and i == self.rear and not self.is_empty():
                array_repr.append(f"[{i}]:{self.queue[i]}(F&R)")
            elif i == self.front and not self.is_empty():
                array_repr.append(f"[{i}]:{self.queue[i]}(F)")
            elif i == self.rear and not self.is_empty():
                array_repr.append(f"[{i}]:{self.queue[i]}(R)")
            else:
                array_repr.append(f"[{i}]:{self.queue[i]}")

        return f"Array: {' | '.join(array_repr)}"

    # Convert active elements to Python list
    def to_list(self):
        if self.is_empty():
            return []

        result = []
        current = self.front
        for _ in range(self.size):
            result.append(self.queue[current])
            current = (current + 1) % self.capacity
        return result

    # Check if queue can accommodate more elements
    def available_space(self):
        return self.capacity - self.size

# Advanced Circular Queue with dynamic display
class VisualCircularQueue(CircularQueue):
    def visual_display(self):
        if self.is_empty():
            return "Queue is empty"

        # Create a visual representation
        visual = ["[ ]"] * self.capacity
        current = self.front

        for i in range(self.size):
            if current == self.front and current == self.rear:
                visual[current] = f"[{self.queue[current]}]F&R"
            elif current == self.front:
                visual[current] = f"[{self.queue[current]}]F"
            elif current == self.rear:
                visual[current] = f"[{self.queue[current]}]R"
            else:
                visual[current] = f"[{self.queue[current]}]"
            current = (current + 1) % self.capacity

        return f"Visual: {' -> '.join(visual)}"

# Test the Circular Queue
if __name__ == "__main__":
    print("=== Circular Queue Implementation ===")
    cq = CircularQueue(5)

    print(f"Initial state: {cq.display_array()}")
    print(f"Capacity: {cq.get_capacity()}, Size: {cq.get_size()}")

    # Test enqueue
    print("\n--- Enqueue Operations ---")
    for i in range(1, 4):
        cq.enqueue(i)
        print(f"Enqueued {i}:")
        print(f"  {cq.display()}")
        print(f"  {cq.display_array()}")

    # Test peek
    print(f"\nFront element: {cq.peek()}")
    print(f"Rear element: {cq.peek_rear()}")

    # Test dequeue
    print("\n--- Dequeue Operations ---")
    for _ in range(2):
        dequeued = cq.dequeue()
        print(f"Dequeued {dequeued}:")
        print(f"  {cq.display()}")
        print(f"  {cq.display_array()}")

    # Test circular nature - add more elements
    print("\n--- Testing Circular Nature ---")
    for i in range(4, 8):
        if not cq.is_full():
            cq.enqueue(i)
            print(f"Enqueued {i}:")
            print(f"  {cq.display()}")
            print(f"  {cq.display_array()}")
        else:
            print(f"Cannot enqueue {i}: Queue is full")

    print(f"\nFinal queue as list: {cq.to_list()}")
    print(f"Available space: {cq.available_space()}")

    # Test Visual Circular Queue
    print("\n=== Visual Circular Queue ===")
    vcq = VisualCircularQueue(4)

    for i in ['A', 'B', 'C']:
        vcq.enqueue(i)
        print(f"After enqueuing {i}: {vcq.visual_display()}")

    vcq.dequeue()
    print(f"After dequeue: {vcq.visual_display()}")

    vcq.enqueue('D')
    vcq.enqueue('E')
    print(f"After filling up: {vcq.visual_display()}")
