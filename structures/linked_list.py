class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, values=()):
        self.head = None
        self.size = 0
        for value in values:
            self.append(value)

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next

    def __len__(self):
        return self.size

    def __repr__(self):
        return " -> ".join(map(str, self)) or "empty"

    def push(self, value):
        self.head = Node(value, self.head)
        self.size += 1

    def append(self, value):
        self.size += 1
        if not self.head:
            self.head = Node(value)
            return
        node = self.head
        while node.next:
            node = node.next
        node.next = Node(value)

    def remove(self, value):
        prev, node = None, self.head
        while node and node.value != value:
            prev, node = node, node.next
        if not node:
            return False
        if prev:
            prev.next = node.next
        else:
            self.head = node.next
        self.size -= 1
        return True

    def reverse(self):
        prev, node = None, self.head
        while node:
            node.next, prev, node = prev, node, node.next
        self.head = prev

    def middle(self):
        slow = fast = self.head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        return slow.value if slow else None


if __name__ == "__main__":
    items = LinkedList([1, 2, 3, 4, 5])
    items.push(0)
    print(items, "size", len(items), "middle", items.middle())
    items.reverse()
    items.remove(3)
    print(items)
