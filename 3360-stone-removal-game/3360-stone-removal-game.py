class Solution:
    def canAliceWin(self, n: int) -> bool:
        l = [10, 19, 27, 34, 40, 45, 49]
        t = [1, 0, 1, 0, 1, 0, 1]

        if n < 10:
            return False

        for i in range(len(l)):
            if i == len(l) - 1:
                if n >= l[i]:
                    return True

            elif n >= l[i] and n < l[i+1]:
                return t[i] == 1

        return False