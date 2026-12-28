class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        count = {} # hashmap to store counts of each letter
        maxf = 0 # this would tell which letter in the hashmap has the highest count currently
        l = 0 # the left counter
        res =  0 # the max window size

        for r in range(len(s)): #using a for loop here, lr are initially on ind=0

            count[s[r]] = count.get(s[r], 0) +1 #get count of s[r] first
            maxf = max(maxf, count[s[r]]) #find max frequency

            while (r-l+1) - maxf > k: #checking if number of replacements is > k
                count[s[l]] -=1 # if yes, need to reduce window, so first reduce frequency of l
                l+=1 #increase l to be plus 1
            
            res = max(res, r-l+1)
        return res
