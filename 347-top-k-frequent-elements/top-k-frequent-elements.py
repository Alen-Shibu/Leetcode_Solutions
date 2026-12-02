class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1

        sorted_dict = dict(sorted(count.items(), key=lambda x: x[1], reverse=True))

        result = []
        for key,value in sorted_dict.items():
            if len(result) != k:
                result.append(key)

        return result