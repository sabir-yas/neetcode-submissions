class Solution:
    def isValid(self, s: str) -> bool:
        
        closeToOpen = {
            "}" : "{",
            "]" : "[",
            ")" : "("
        }

        stack = []
        
        for i in s:

            if i in closeToOpen and len(stack) >=1:
                if closeToOpen[i] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        
        return len(stack) ==0
