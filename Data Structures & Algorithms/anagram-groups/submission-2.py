class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _dict ={}
        for i in strs:
            count = [0] * 26
            for c in i:
                index = ord(c) - ord('a')
                count[index] += 1
            key = tuple(count)
            if key in _dict:
                _dict[key].append(i)
            else:
                _dict[key] = [i]
        return list(_dict.values())


        