class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def has_cycle(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False


# Create list
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)

# Create a cycle manually
ll.head.next.next.next.next = ll.head.next  # 40 -> 20

print("Cycle Detected:", ll.has_cycle())