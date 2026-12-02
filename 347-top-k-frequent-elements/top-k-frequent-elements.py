class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1 
 
        bucket = []

        for _ in range(len(nums)+1):
            bucket.append([])

        for key,value in count.items():
            bucket[value].append(key)

        res = []

        for nums in reversed(bucket):
            for num in nums:
                if(len(res)!=k):
                    res.append(num)

        return res
