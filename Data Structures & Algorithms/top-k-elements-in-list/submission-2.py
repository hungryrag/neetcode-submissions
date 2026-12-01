class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for n in nums:
            if n in freqMap:
                freqMap[n] = freqMap[n]+1
            else:
                freqMap[n] = 1

        minheap = []
        for (key, val) in freqMap.items():
            heapq.heappush(minheap, (val, key))
            if (len(minheap) > k):
                heapq.heappop(minheap)

        return [x[1] for x in minheap]