class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # push
    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    # pop
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        removed = self.top.data
        self.top = self.top.next
        return removed

    # peek
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.top.data

    # is empty
    def isEmpty(self):
        return self.top is None


s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.pop()

print(s.peek())
print(s.isEmpty())
