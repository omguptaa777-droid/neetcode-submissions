class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        minHeap = []

        for num,fro,to in trips:
            heapq.heappush(minHeap,[fro,to,num])
        
        prev_fro,prev_to,prev_num = heapq.heappop(minHeap)
        q = deque()
        q.append([prev_to,prev_num])

        total = prev_num
        while minHeap:
            curr_fro,curr_to,curr_num = heapq.heappop(minHeap)
            
            # if prev_to <= curr_fro:
            while q and q[0][0] <= curr_fro:
                _,num = q.popleft()
                total -= num

            total += curr_num
            q.append([curr_to,curr_num])
            if total > capacity:
                return False
            
            prev_fro,prev_to,prev_num = curr_fro,curr_to,curr_num
        
        return True
