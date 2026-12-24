class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        prefix,sufix = 1,1

        for i in range(0,len(nums)):
            if prefix == 0:
                prefix = 1
            if sufix == 0:
                sufix = 1
                
            
            prefix = nums[i] * prefix
            sufix = nums[len(nums)-1-i] * sufix
            res = max(res,prefix,sufix,nums[i])

        return res