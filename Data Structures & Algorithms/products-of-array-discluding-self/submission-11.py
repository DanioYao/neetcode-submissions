class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        lst = []
        zero_check = 0
        for num in nums:
            if num == 0:
                zero_check+=1
                num = 1
            product *= num
        print(zero_check)
        for i in range(len(nums)):    
            if nums[i] != 0 and zero_check == 0:
                lst.append(int(product/nums[i]))
            elif nums[i] != 0 and zero_check == 1:
                lst.append(0)
            elif zero_check > 1:
                lst.append(0)
            else:
                lst.append(product)
        return lst
            