class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans=[0,0]
        
        # for i in range (len(nums)-1):
        #     for j in range (i+1 ,len(nums) ):
        #         if nums[i]+nums[j]==target:
        #             ans[0]=i
        #             ans[1]=j
        
        # return ans 

        hashmap = {}
        for i in range(len(nums)):
           hashmap[nums[i]]=i

        for i in range (len(nums)):
            need = target - nums[i]
            if need in hashmap and hashmap[need]!=i:
                return [i,hashmap[need]]

        return []

           


        


        