class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for pos, num in enumerate(nums):
            nums_dict[num] = pos
        print(nums_dict)
        for pos, num in enumerate(nums):
            diff = target - num
            if diff in nums_dict and pos != nums_dict[diff]:
                return [pos, nums_dict[diff]]
        return []

