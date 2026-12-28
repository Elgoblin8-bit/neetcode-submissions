class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        length = len(nums)
        result = [0] * length
        before = [0] * length
        after = [0] * length

        before[0] = 1
        for i in range(1, length):
            before[i] = nums[i - 1] * before[i - 1]
        after[length - 1] = 1
        for i in range(length - 2, -1, -1):
            after[i] = nums[i + 1] * after[i + 1]

        for i in range(length):
            result[i] = before[i] * after[i]

        return result

         


    

