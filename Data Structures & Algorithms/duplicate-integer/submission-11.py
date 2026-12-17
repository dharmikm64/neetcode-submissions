class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        myMap = {} 

        for i in range(len(nums)):
            if nums[i] in myMap: 
                return True 
            myMap[nums[i]] = 0
        return False 