                                      # BRUTE FORCE
# n = len(nums)
# maxsum = float ('-inf') use for minus infinity 
# for i in range (n):
#     curr_sum = 0 
#     for end in range (i,n):
#         curr_sum += nums[end]
#         maxsum = max ( curr_sum , maxsum)
# print(maxsum)
# //////////////////////////////////////////////////////////////////////////////////
#                                       KADANE ALGO

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum=0
        max_sum=float ('-inf')
        n=len(nums)

        for i in range(n):
            curr_sum += nums[i]
            max_sum = max (curr_sum , max_sum)
            
            if curr_sum < 0:
                curr_sum = 0

        return max_sum

        