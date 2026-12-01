class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for n in nums:
            if n in freqMap:
                freqMap[n] = freqMap[n]+1
            else:
                freqMap[n] = 1

        sortedFreqMap = dict(sorted(freqMap.items(), key= lambda item: item[1], reverse=True))
        # print(sortedFreqMap)

        return list(sortedFreqMap)[:k]