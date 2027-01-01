class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        from collections import Counter

        count = Counter(nums)

        buckets = [[] for _ in range(len(nums) + 1)]

        for num ,c in count.items():
            buckets[c].append(num)

        res = []

        for c in range(len(nums) , 0 , -1):
            for num in buckets[c]:
                res.append(num)

                if len(res) == k:
                    return res


        