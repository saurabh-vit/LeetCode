class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        l = []
        sum = 0
        for i in nums:
            sum = sum + i
            l.append(sum)
        return l