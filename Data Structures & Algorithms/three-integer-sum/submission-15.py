class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        #brute force- use 3 loops

        nums.sort()

        l, r =1, len(nums)-1

        arr = []

        for i,num  in enumerate(nums):

            # Skip duplicate first elements to avoid repeating triplets.
            # The for loop automatically advances i when we use continue.
            if i > 0 and num == nums[i-1]:
                continue
            
            l, r = i+1, len(nums) -1 
            while l < r:

                threeSum = num + nums[l] + nums[r]
                if threeSum == 0:
                    arr.append([num, nums[l], nums[r]])

                    l+=1
                    # Skip duplicate second elements to avoid repeating triplets. # Unlike the for loop, we must manually advance the pointer.
                    while nums[l-1] == nums[l] and l < r:
                        l+=1

                elif threeSum < 0:
                    l+=1
                elif threeSum > 0:
                    r-=1
                

        return arr


    