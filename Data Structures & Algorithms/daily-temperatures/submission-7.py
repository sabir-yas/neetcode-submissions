class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []
        arr = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            
            while stack and t > stack[-1][1]:
                stackInd, stackT = stack.pop()
                arr[stackInd] = i - stackInd

            stack.append((i,t))
        
        return arr