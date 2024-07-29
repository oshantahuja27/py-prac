from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Bst:
    def __init__(self, values=()):
        self.root = None
        for value in values:
            self.add(value)

    def add(self, value):
        if not self.root:
            self.root = Node(value)
            return True
        node = self.root
        while node.value != value:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if not child:
                setattr(node, side, Node(value))
                return True
            node = child
        return False

    def __contains__(self, value):
        node = self.root
        while node and node.value != value:
            node = node.left if value < node.value else node.right
        return node is not None

    def __iter__(self):
        def walk(node):
            if node:
                yield from walk(node.left)
                yield node.value
                yield from walk(node.right)

        return walk(self.root)

    def remove(self, value):
        self.root = self._remove(self.root, value)

    def _remove(self, node, value):
        if not node:
            return None
        if value < node.value:
            node.left = self._remove(node.left, value)
        elif value > node.value:
            node.right = self._remove(node.right, value)
        elif not node.left or not node.right:
            return node.left or node.right
        else:
            # swap in next bigger value
            heir = node.right
            while heir.left:
                heir = heir.left
            node.value = heir.value
            node.right = self._remove(node.right, heir.value)
        return node

    def height(self):
        def deep(node):
            return 1 + max(deep(node.left), deep(node.right)) if node else 0

        return deep(self.root)

    def levels(self):
        out, queue = [], deque([self.root] if self.root else [])
        while queue:
            out.append([node.value for node in queue])
            for _ in range(len(queue)):
                node = queue.popleft()
                queue.extend(child for child in (node.left, node.right) if child)
        return out


if __name__ == "__main__":
    tree = Bst([8, 3, 10, 1, 6, 14, 4])
    print("sorted", list(tree))
    print("levels", tree.levels(), "height", tree.height())
    tree.remove(3)
    print("after remove", tree.levels(), 3 in tree)
