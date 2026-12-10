class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        # "1,0,1,1..." : [act, cat]
        revMap = defaultdict(list)

        for i in strs:
            arr = [0]*26

            for j in i:
                arr[ord(j) - ord("a")] +=1

            revMap[tuple(arr)].append(i)    

        return list(revMap.values())