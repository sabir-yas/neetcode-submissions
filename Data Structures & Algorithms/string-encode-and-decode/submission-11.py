class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        #  5#Hello5#World
        for i in strs:
            res += str(len(i)) + "#" + i
        return res

    def decode(self, s: str) -> List[str]:

        i = 0
        res=[]

        while i < len(s):

            j=i
            while s[j] != "#":
                j+=1
            
            length= int(s[i:j])
            string = s[j+1: j+1+length]
            res.append(string)

            i=j+1+length
        
        return res 
        