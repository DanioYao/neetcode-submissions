class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        NumSet = set(nums)
        for num in nums:
            if (num - 1) not in NumSet:
                length = 0
                while (num + length) in NumSet:
                    length += 1
                longest = max(longest, length)
        return longest
        
