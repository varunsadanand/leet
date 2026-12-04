class Solution:
    def checkString(self, s: str) -> bool:
        f=0
        for i in s:
            if i=='b':
                f=1
            if f==1 and i=='a':
                return False
        return True