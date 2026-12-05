class Solution:
    def resultingString(self, s: str) -> str:
        ans=[]
        for i in s:
            if ans and (abs(ord(ans[-1])-(ord(i)))==1 or abs(ord(ans[-1])-(ord(i)))==25):
                ans.pop()
            else:
                ans.append(i)
        return ''.join(ans)