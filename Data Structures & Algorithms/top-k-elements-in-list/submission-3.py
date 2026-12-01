class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = Counter(nums)

        minheap = []
        for (key, val) in freqMap.items():
            heapq.heappush(minheap, (val, key))
            if (len(minheap) > k):
                heapq.heappop(minheap)

        return [x[1] for x in minheap]