class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = r = 0
        total = 0
        res = float("inf")

        while r < len(nums):
            total += nums[r]                        # Q1 grow

            while total >= target:         # Q2 if or while?
                res = min(res, r - l + 1)             # Q3
                total -= nums[l]
                l += 1

            r += 1
        return 0 if res == float("inf") else res                      # Q4