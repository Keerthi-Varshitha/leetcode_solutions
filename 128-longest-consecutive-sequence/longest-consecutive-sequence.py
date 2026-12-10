class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        a=set(nums)
        long=0
        curr_streak=1
        for n in a:
            if (n-1) not in a:
                curr_num=n
                curr_streak=1
                while (curr_num+1) in a:
                    curr_num+=1
                    curr_streak+=1
            long=max(long,curr_streak)
        return long
