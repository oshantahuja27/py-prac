from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple

Point = namedtuple("Point", "x y")


def group_by(items, key):
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def is_anagram(a, b):
    return Counter(a.replace(" ", "")) == Counter(b.replace(" ", ""))


class LruCache:
    def __init__(self, size):
        self.size = size
        self.data = OrderedDict()

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.size:
            self.data.popitem(last=False)


if __name__ == "__main__":
    print("top letters", Counter("mississippi").most_common(2))
    print("group", group_by(["ant", "bee", "ape", "bat"], lambda w: w[0]))
    print("anagram", is_anagram("dormitory", "dirty room"))

    recent = deque(maxlen=3)
    for n in range(6):
        recent.append(n)
    recent.rotate(1)
    print("deque", list(recent))

    spot = Point(3, 4)
    print("point", spot, spot._replace(x=9))
    print("chain", ChainMap({"color": "red"}, {"color": "blue", "size": 2})["size"])
