class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        MOD = 10**9 + 7
        max_val = max(instructions)
        tree = [0] * (max_val + 1)

        def query(i):
            total = 0
            while i > 0:
                total += tree[i]
                i -= i & -i
            return total

        def update(i):
            while i <= max_val:
                tree[i] += 1
                i += i & -i

        cost = 0

        for i, num in enumerate(instructions):
            smaller = query(num - 1)
            greater = i - query(num)
            cost += min(smaller, greater)
            update(num)

        return cost % MOD   