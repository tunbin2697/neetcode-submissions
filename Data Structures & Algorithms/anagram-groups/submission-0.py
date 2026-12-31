class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for i,v in enumerate(strs):
            if group.get(str(sorted(v))) is not None:
                group[str(sorted(v))].append(i)
            else:
                group[str(sorted(v))] = [i]
        res = []
        for v in group.values():
            res.append([strs[i] for i in v])
        return res