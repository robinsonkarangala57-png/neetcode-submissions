class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if nums.count(0)>1:
            return [0]*len(nums)
        elif nums.count(0)==1:
            prod=1
            for num in nums:
                if num!=0:
                    prod*=num
            for i in range(len(nums)):
                if nums[i]!=0:
                    nums[i]=0
                else:
                    nums[i]=int(prod)
        else:
            prod=1
            for num in nums:
                prod*=num
            for i in range(len(nums)):
                nums[i]=int(prod/nums[i])
        return nums