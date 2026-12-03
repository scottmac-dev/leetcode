class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        l = len(nums)
        res = []
        nums = sorted(nums)
        def build(idx: int, current: list[int]):         
            if idx == l:
                res.append(current)
                return
            new = current + [nums[idx]]
            build(idx + 1, new)

            n = nums[idx]
            j = idx + 1
            while j < l and n == nums[j]:
                j += 1
            build(j, current)

        build(0, [])
        return res
