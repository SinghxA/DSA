class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq={}
        ans=[]
        for i in nums:
            if i in freq:
                freq[i]=freq[i]+1
            
            else:
                freq[i]=1

        for key,value in freq.items():
            if value > len(nums)/3:
                ans.append(key)
        return ans
               
                
        