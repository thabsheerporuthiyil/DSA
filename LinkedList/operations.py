# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Insert at position
    def insert_at_pos(self, data, pos):
        new_node = Node(data)

        if pos == 0:
            self.insert_at_beginning(data)
            return

        current = self.head
        for _ in range(pos - 1):
            if current is None:
                print("Pos out of range")
                return
            current = current.next

        if current is None:
            print("Pos out of range")
            return

        new_node.next = current.next
        current.next = new_node

    # delete from beginning
    def delete_from_begin(self):
        if self.head is None:
            print("List is empty")
            return

        self.head = self.head.next

    # delete from end
    def delete_from_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        current = self.head
        while current.next.next:
            current = current.next
        current.next = None

    # delete by value
    def delete_by_value(self, key):
        current = self.head

        if current and current.data == key:
            self.head = current.next
            return

        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        if current is None:
            print("Value not found")

        prev.next = current.next

    # reverse linked list
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    # Traverse list (print list)
    def traverse(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def length(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next
        return count


l1 = LinkedList()
l1.insert_at_beginning(10)
l1.insert_at_beginning(20)

l1.insert_at_end(30)
l1.insert_at_pos(50, 1)
# l1.delete_from_begin()
# l1.delete_from_end()
l1.delete_by_value(10)
l1.traverse()
l1.reverse()
l1.traverse()
print(l1.length())
