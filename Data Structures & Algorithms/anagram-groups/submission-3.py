class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _dict = {}
        for i in strs:
            key = "".join(sorted(i))
            if key in _dict:
                _dict[key].append(i)
            else:
                _dict[key] = [i]
        return list(_dict.values())




        