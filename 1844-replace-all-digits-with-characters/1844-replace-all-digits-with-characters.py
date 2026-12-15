class Solution:
    def replaceDigits(self, s: str) -> str:
        sst=""
        for i in range(len(s)):
            if s[i].isdigit():
                pre=chr(ord(s[i - 1]) + int(s[i]))
                sst+=pre
            else:
                sst+=s[i]
        return sst
