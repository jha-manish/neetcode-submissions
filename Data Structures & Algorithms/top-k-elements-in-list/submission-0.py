class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        topk = {}
        top = []
        buckets = [[] for i in range(len(nums) + 1)]

        for a in nums:
            topk[a] = 1 + topk.get(a, 0)

        for num, freq in topk.items():
            buckets[freq].append(num)
            
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                top.append(num)

                if len(top) == k:
                    return top