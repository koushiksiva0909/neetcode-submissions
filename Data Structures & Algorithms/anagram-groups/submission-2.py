class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for word in strs:
            count=[0]*26
            for C in word:
                count[ord(C)-ord('a')]+=1
            Key=tuple(count)
            if Key in result:
                result[Key].append(word)
            else :
                result[Key]=[word]
        return list(result.values())

