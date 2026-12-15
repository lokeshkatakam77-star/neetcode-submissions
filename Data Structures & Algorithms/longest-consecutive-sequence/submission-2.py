class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        arr = sorted(s)

        curr_streak = 1
        best_streak = 1
        if(len(nums)==0):
            return 0
        for i in range(1,len(arr)):
            if(arr[i]==arr[i-1]+1):
                curr_streak+=1
                best_streak = max(best_streak,curr_streak)
            else:
                curr_streak = 1
        return best_streak




        