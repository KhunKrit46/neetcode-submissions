class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26
        for t in tasks:
            freq[ord(t) - ord('A')] += 1
        
        maxHeap = [f for f in freq if f > 0]
        heapq.heapify_max(maxHeap)

        time = 0
        q = deque()

        while maxHeap or q:
            time += 1

            if maxHeap:
                cnt = heapq.heappop_max(maxHeap) - 1
                if cnt > 0:
                    q.append((cnt, time + n))

            if q and q[0][1] == time:
                heapq.heappush_max(maxHeap, q.popleft()[0])
        
        return time
                

