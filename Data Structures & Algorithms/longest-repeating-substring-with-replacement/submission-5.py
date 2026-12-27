class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        count = {} # hashmap to store counts of each letter
        maxf = 0 # this would tell which letter in the hashmap has the highest count currently
        l = 0 # the left counter
        res =  0 # the max window size

        for r in range(len(s)):

            count[s[r]] = count.get(s[r], 0) +1
            maxf = max(maxf, count[s[r]])

            while (r-l+1) - maxf > k:
                count[s[l]] -=1
                l+=1
            
            res = max(res, r-l+1)
        return res
