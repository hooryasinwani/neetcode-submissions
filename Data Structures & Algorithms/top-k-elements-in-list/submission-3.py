class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        _dict = {}
        for num in nums:
            if num in _dict:
                _dict[num]+=1
            else:
                _dict[num]=1
        
        arr = []
        for key, val in _dict.items():
            arr.append([val, key])
        arr.sort()
        res = []
        while len(res)<k:
            res.append(arr.pop()[1])
        return res
        
        