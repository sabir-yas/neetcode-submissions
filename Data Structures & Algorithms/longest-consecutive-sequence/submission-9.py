class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hashSet = set(nums)
        maxCount =0
        for i in nums:
            
            if (i-1) not in hashSet:
                count = 0
                while (i+count) in hashSet:
                    count+=1
                maxCount = max(maxCount, count)        
        return maxCount
                    