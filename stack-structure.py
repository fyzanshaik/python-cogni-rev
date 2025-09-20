# Stack Implementation (LIFO - Last In First Out)
# Elements are added and removed from the same end (top)
# Time: Push O(1), Pop O(1), Peek O(1)
# Space: O(n)

class Stack:
    def __init__(self, capacity=None):
        self.items = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        if self.capacity is None:
            return False
        return len(self.items) == self.capacity

    def size(self):
        return len(self.items)

    # Add element to top - O(1)
    def push(self, data):
        if self.is_full():
            raise Exception("Stack overflow: Stack is full")
        self.items.append(data)

    # Remove and return top element - O(1)
    def pop(self):
        if self.is_empty():
            raise Exception("Stack underflow: Stack is empty")
        return self.items.pop()

    # Return top element without removing - O(1)
    def peek(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.items[-1]

    # Display stack contents(displays are not exactly needed much, you could just copy the stack in a new variable, keep popping and printing until
    # it reaches the end i.e the bottom or top==bottom)
    def display(self):
        if self.is_empty():
            return "Stack is empty"

        # Display from top to bottom
        result = []
        for i in range(len(self.items) - 1, -1, -1):
            if i == len(self.items) - 1:
                result.append(f"{self.items[i]} <- Top")
            else:
                result.append(str(self.items[i]))

        return "\n".join(result)

    # Convert to Python list (bottom to top)
    def to_list(self):
        return self.items.copy()

    # Clear all elements
    def clear(self):
        self.items = []

# --------------------------------------------------------------------------------------------------------------------------------

# Stack using Linked List (alternative implementation) NOT NEEDED JUST WROTE FOR MY OWN LEARNING
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedStack:
    def __init__(self):
        self.head = None  # Top of stack
        self.stack_size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self.stack_size

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.stack_size += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Stack underflow: Stack is empty")

        data = self.head.data
        self.head = self.head.next
        self.stack_size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.head.data

    def display(self):
        if self.is_empty():
            return "Stack is empty"

        result = []
        current = self.head
        is_top = True
        while current:
            if is_top:
                result.append(f"{current.data} <- Top")
                is_top = False
            else:
                result.append(str(current.data))
            current = current.next

        return "\n".join(result)

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.insert(0, current.data)  # Insert at beginning to maintain bottom-to-top order
            current = current.next
        return result

# Practical Applications of Stack
class StackApplications:
    @staticmethod
    def check_balanced_parentheses(expression):
        """Check if parentheses are balanced using stack"""
        stack = Stack()
        pairs = {'(': ')', '[': ']', '{': '}'}

        for char in expression:
            if char in pairs:  # Opening bracket
                stack.push(char)
            elif char in pairs.values():  # Closing bracket
                if stack.is_empty():
                    return False
                if pairs[stack.pop()] != char:
                    return False

        return stack.is_empty()

    @staticmethod
    def reverse_string(s):
        """Reverse a string using stack"""
        stack = Stack()

        # Push all characters
        for char in s:
            stack.push(char)

        # Pop all characters
        reversed_str = ""
        while not stack.is_empty():
            reversed_str += stack.pop()

        return reversed_str

    @staticmethod
    def evaluate_postfix(expression):
        """Evaluate postfix expression using stack"""
        stack = Stack()
        operators = {'+', '-', '*', '/'}

        tokens = expression.split()

        for token in tokens:
            if token not in operators:
                stack.push(int(token))
            else:
                b = stack.pop()
                a = stack.pop()

                if token == '+':
                    result = a + b
                elif token == '-':
                    result = a - b
                elif token == '*':
                    result = a * b
                elif token == '/':
                    result = a / b

                stack.push(result)

        return stack.pop()

# Test the Stack implementations
if __name__ == "__main__":
    print("=== Array-based Stack ===")
    stack = Stack(capacity=5)

    # Test push operations
    for i in range(1, 4):
        stack.push(i)
        print(f"Pushed {i}")
        print(stack.display())
        print(f"Size: {stack.size()}\n")

    # Test peek
    print(f"Top element: {stack.peek()}")

    # Test pop operations
    print("\n--- Pop Operations ---")
    while not stack.is_empty():
        popped = stack.pop()
        print(f"Popped: {popped}")
        if not stack.is_empty():
            print(stack.display())
        else:
            print("Stack is now empty")
        print()

    print("=== Linked List-based Stack ===")
    linked_stack = LinkedStack()

    # Test with strings
    items = ['A', 'B', 'C', 'D']
    for item in items:
        linked_stack.push(item)
        print(f"Pushed {item}")
        print(linked_stack.display())
        print()

    print(f"Stack as list: {linked_stack.to_list()}")

    # Test applications
    print("\n=== Stack Applications ===")

    # Balanced parentheses
    expressions = ["(())", "([{}])", "(()", "([)]"]
    for expr in expressions:
        result = StackApplications.check_balanced_parentheses(expr)
        print(f"'{expr}' is balanced: {result}")

    # String reversal
    original = "Hello World"
    reversed_str = StackApplications.reverse_string(original)
    print(f"Original: {original}")
    print(f"Reversed: {reversed_str}")

    # Postfix evaluation
    postfix = "3 4 + 2 * 7 /"
    result = StackApplications.evaluate_postfix(postfix)
    print(f"Postfix '{postfix}' = {result}")
