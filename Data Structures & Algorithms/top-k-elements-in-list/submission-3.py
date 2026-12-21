class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    

        freq = {}
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        
        # push to heap 
        heap = []
        for number, frequency in freq.items():
            heap.append((-frequency, number))

        #heapify
        heapq.heapify(heap)

        # pop from heap k times
        res = []
        i = 0
        while i < k:
            res.append(heapq.heappop(heap)[1])
            i += 1

        return res
            
