class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1
            if freq[i] > 1:
                return True
        return False