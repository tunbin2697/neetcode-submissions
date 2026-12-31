class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = [f"{len(s)}#{s}" for s in strs]
        return ''.join(parts)

    def decode(self, s: str) -> List[str]:
        res = []
        start=0
        i = 0
        while i < len(s):
            sep_i = s.find("#", i)
            length=s[i:sep_i]
            end=i+len(length)+1+int(length)
            start= sep_i+1
            res.append(s[start:end])
            i = end
        return res
