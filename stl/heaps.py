import heapq


def top_k(values, k):
    return heapq.nlargest(k, values)


def merge_sorted(*lists):
    return list(heapq.merge(*lists))


class RunningMedian:
    # low half is negated max heap
    def __init__(self):
        self.low = []
        self.high = []

    def add(self, value):
        heapq.heappush(self.low, -value)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if not self.low:
            return None
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (self.high[0] - self.low[0]) / 2


if __name__ == "__main__":
    print("top 3", top_k([5, 1, 9, 7, 3], 3))
    print("merged", merge_sorted([1, 4], [2, 3], [0, 9]))
    median = RunningMedian()
    for n in (5, 2, 10, 4):
        median.add(n)
        print("add", n, "median", median.median())

    jobs = [(2, "reply mails"), (1, "fix bug"), (3, "clean desk")]
    heapq.heapify(jobs)
    while jobs:
        print(heapq.heappop(jobs))
