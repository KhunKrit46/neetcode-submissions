class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        count = 0

        for p in points:
            d = (p[0] ** 2 + p[1] ** 2) ** 0.5
            heapq.heappush_max(max_heap, (d, p))
            count += 1
            if count > k:
                heapq.heappop_max(max_heap)

        res = []
        for node in max_heap:
            res.append(node[1])

        return res



        
