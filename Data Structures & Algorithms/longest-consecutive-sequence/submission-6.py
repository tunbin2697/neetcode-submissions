class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        if len(s) <= 1:
            return len(s)

        graph = {}
        best = 1

        for x in s:
            l = x - 1 if x - 1 in s else x
            r = x + 1 if x + 1 in s else x
            if l == r:
                continue

            gl = graph.setdefault(l, [l, r])
            gr = graph.setdefault(r, [l, r])
            lm, rm = gl[0], gr[1]

            graph.setdefault(lm, [lm, rm])[1] = rm
            graph.setdefault(rm, [lm, rm])[0] = lm

            span = rm - lm + 1
            if span > best:
                best = span

        return best