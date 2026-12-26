class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        res = set()
        l = 0
        fin =0
        for r in range(len(s)):

            while s[r] in res:
                res.remove(s[l])
                l+=1

            res.add(s[r]) # should be adding s[r] nor s[l]
            fin = max(fin, r-l+1)
        
        return fin