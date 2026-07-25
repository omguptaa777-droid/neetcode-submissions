class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        happy = ""
        maxHeap = []

        if a:
            maxHeap.append([-a,'a'])
        if b:
            maxHeap.append([-b,'b'])
        if c:
            maxHeap.append([-c,'c'])
        
        heapq.heapify(maxHeap)
        
        while maxHeap:
            freq,ch = heapq.heappop(maxHeap)
            if len(happy) > 1 and happy[-1] == happy[-2] == ch:
                if not maxHeap:
                    break
                freq2,ch2 = heapq.heappop(maxHeap)
                happy += ch2
                freq2 += 1
                if freq2:
                    heapq.heappush(maxHeap,[freq2,ch2])
                heapq.heappush(maxHeap,[freq,ch])
            else:
                happy += ch
                freq += 1
                if freq:
                    heapq.heappush(maxHeap,[freq,ch])
            
        return happy