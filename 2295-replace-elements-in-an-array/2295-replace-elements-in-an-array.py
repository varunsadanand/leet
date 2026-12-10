class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        s={}
        for i in range(len(nums)):
            s[nums[i]]=i

        for i in operations:
            idx=s[i[0]]
            nums[idx]=i[1]

            s[i[1]]=idx
            del s[i[0]]
        return nums