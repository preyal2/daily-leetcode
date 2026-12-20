class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        highs = [-1]
        lows = [-1]
        total = ending = 0

        for i, x in enumerate(nums):
            while highs[-1] != -1 and nums[highs[-1]] <= x:
                j = highs.pop()
                ending += (x - nums[j]) * (j - highs[-1])
            highs.append(i)

            while lows[-1] != -1 and nums[lows[-1]] >= x:
                j = lows.pop()
                ending += (nums[j] - x) * (j - lows[-1])
            lows.append(i)

            total += ending

        return total