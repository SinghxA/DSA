class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dict = {}
        for i in nums:
            if i in dict:
                dict[i]=dict[i]+1
            
            else:
                dict[i]=1

        for key,count in dict.items():
            if count > len(nums)/2:
                return key

          

            

        