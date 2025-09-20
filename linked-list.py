# Linked List Implementation
# A linked list is a linear data structure where elements are stored in nodes
# Each node contains data and a reference (link) to the next node
# Time: Insert/Delete at beginning O(1), Search O(n), Access O(n)
# Space: O(n)
#FOCUS ONLY AT THE NODE CLASS AND REST ALL ARE EASY TO UNDERSTAND
# a single node when created will have the data and no reference to any node, its our job to make the logic for it to point somewhere
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.head is None

    def get_size(self):
        return self.size

    # Insert at the beginning - O(1)
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    # Insert at the end - O(n)
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    # Insert at specific position - O(n)
    def insert_at_position(self, position, data):
        if position < 0 or position > self.size:
            raise IndexError("Position out of range")

        if position == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        current = self.head
        for i in range(position - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    # Delete from beginning - O(1)
    def delete_from_beginning(self):
        if self.is_empty():
            raise Exception("List is empty")

        deleted_data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return deleted_data

    # Delete from end - O(n)
    def delete_from_end(self):
        if self.is_empty():
            raise Exception("List is empty")

        if self.head.next is None:  # Only one element
            deleted_data = self.head.data
            self.head = None
            self.size -= 1
            return deleted_data

        current = self.head
        while current.next.next:
            current = current.next

        deleted_data = current.next.data
        current.next = None
        self.size -= 1
        return deleted_data

    # Delete by value - O(n)
    def delete_by_value(self, data):
        if self.is_empty():
            raise Exception("List is empty")

        if self.head.data == data:
            return self.delete_from_beginning()

        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        if current.next is None:
            raise ValueError(f"Value {data} not found")

        deleted_data = current.next.data
        current.next = current.next.next
        self.size -= 1
        return deleted_data

    # Search for a value - O(n)
    def search(self, data):
        current = self.head
        position = 0
        while current:
            if current.data == data:
                return position
            current = current.next
            position += 1
        return -1

    # Get element at position - O(n)
    def get(self, position):
        if position < 0 or position >= self.size:
            raise IndexError("Position out of range")

        current = self.head
        for i in range(position):
            current = current.next
        return current.data

    # Display the list
    def display(self):
        if self.is_empty():
            return "List is empty"

        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) + " -> None"

    # Convert to Python list
    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

# Test the Linked List
if __name__ == "__main__":
    ll = LinkedList()

    # Test insertions
    ll.insert_at_beginning(1)
    ll.insert_at_beginning(2)
    ll.insert_at_end(3)
    ll.insert_at_end(4)
    print(f"After insertions: {ll.display()}")

    # Test search
    print(f"Search 3: position {ll.search(3)}")
    print(f"Search 5: position {ll.search(5)}")

    # Test get
    print(f"Element at position 1: {ll.get(1)}")

    # Test deletions
    print(f"Deleted from beginning: {ll.delete_from_beginning()}")
    print(f"After deletion: {ll.display()}")

    print(f"Deleted by value 3: {ll.delete_by_value(3)}")
    print(f"Final list: {ll.display()}")

    print(f"Size: {ll.get_size()}")
    print(f"As Python list: {ll.to_list()}")
