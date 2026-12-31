class Solution:

    def encode(self, strs: List[str]) -> str:
        l = ""
        for i in strs:
            l += str(len(i)) + "." + i
        return l
    def decode(self, s: str) -> List[str]:
        l = []
        c = 0
        while c < len(s):
            j = c
            while s[j] != ".":
                j += 1
            leng = int(s[c:j])
            l.append(s[j + 1: j + 1 + leng])
            c = j + 1 + leng
        return l
            