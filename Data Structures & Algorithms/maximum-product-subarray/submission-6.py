class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minp, maxp = 1,1
        res = nums[0]

        for i in range(len(nums)):

            if nums[i] == "0":
                minp = 1
                maxp = 1
            temp = maxp * nums[i]
            maxp= max(maxp * nums[i], minp *nums[i], nums[i])
            minp = min( temp, minp* nums[i], nums[i])
            res = max(res, nums[i], maxp)

        return res