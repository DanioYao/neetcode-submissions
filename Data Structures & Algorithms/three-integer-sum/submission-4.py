class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_dict = {}
        output = set()
        for num in nums:
            if num not in nums_dict:
                nums_dict[num] = 1
            else:
                nums_dict[num] += 1

        for i in range(len(nums)):
            main_target = -nums[i]

            # take nums[i] out
            if nums_dict[nums[i]] > 1:
                nums_dict[nums[i]] -= 1
            else:
                del nums_dict[nums[i]]

            for number in nums_dict:
                target = main_target - number
                if target in nums_dict:
                    if target != number or nums_dict[number] >= 2:
                        output.add(tuple(sorted([nums[i], number, target])))

            # put nums[i] back
            nums_dict[nums[i]] = nums_dict.get(nums[i], 0) + 1

        return [list(t) for t in output]