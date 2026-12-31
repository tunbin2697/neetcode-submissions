class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for i, v in enumerate(strs):
            key = tuple(sorted(v))
            group.setdefault(key, []).append(i)

        res = []
        for idxs in group.values():
            res.append([strs[i] for i in idxs])
        return res