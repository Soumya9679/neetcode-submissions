class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            length = len(s)
            res += f"{length}" + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        num = ""
        word = ""
        count = 0
        for c in s:
            if count:
                word += c
                count -= 1
                if not count:
                    res.append(word)
                    word = ""
                continue

            if c == '#':
                count = int(num)
                if not count:
                    res.append(word)
                num = ""
                continue
            
            num += c
            
        return res
