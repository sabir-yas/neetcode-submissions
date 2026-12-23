class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        res = set()
        fin = 0
        l = 0
        for r in range(len(s)):

            while s[r] in res:
                res.remove(s[l])
                l+=1
            
            res.add(s[r])
            fin = max(fin, r-l+1)
        return fin