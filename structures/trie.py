class Trie:
    def __init__(self, words=()):
        self.root = {}
        for word in words:
            self.add(word)

    def add(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["end"] = True

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            node = node.get(ch)
            if node is None:
                return None
        return node

    def __contains__(self, word):
        node = self._walk(word)
        return bool(node and "end" in node)

    def complete(self, prefix):
        found = []

        def collect(node, word):
            if "end" in node:
                found.append(word)
            for ch in sorted(key for key in node if key != "end"):
                collect(node[ch], word + ch)

        start = self._walk(prefix)
        if start is not None:
            collect(start, prefix)
        return found


if __name__ == "__main__":
    trie = Trie(["car", "card", "care", "cat", "dog"])
    print(trie.complete("car"), "ca" in trie, "cat" in trie)
