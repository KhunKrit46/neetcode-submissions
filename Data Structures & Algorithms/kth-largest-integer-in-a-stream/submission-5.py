class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        self.count = 0
        for num in nums:
            if self.count < k:
                heapq.heappush(self.heap, num)
                self.count += 1
            elif num > self.heap[0]:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap, num)

    def add(self, val: int) -> int:
        if self.count < self.k:
            heapq.heappush(self.heap, val)
            self.count += 1
        elif val > self.heap[0]:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        return self.heap[0]

        
