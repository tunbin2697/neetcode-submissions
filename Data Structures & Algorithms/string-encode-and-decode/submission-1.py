class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for i in strs:
            res = ''.join([res, str(len(i)),"#", i])
        return res 

    def decode(self, s: str) -> List[str]:
        res = []
        while len(s)>0:
            if s[0] == "0":
                res.append('')
                s = s[2:]
            else:
                lenght = s.split("#", 1)[0]
                res.append(s[(len(lenght)+1):(len(lenght)+int(lenght)+ 1)])
                s = s[len(lenght)+int(lenght)+ 1:]
        return res