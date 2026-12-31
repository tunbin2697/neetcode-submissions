class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        f_list = []
        for i, v in enumerate(nums):
            if freq.get(v) is not None:
                freq[v] += 1
            else:
                freq[v] = 1
        for n,v in freq.items():
            f_list.append([v,n])
        f_list.sort(reverse=True)
        res = []
        for i in range(k):
            res.append(f_list[i][1])
        return res