class Solution:
    def sortColors(self, nums: list[int]) -> None:
        hash = {}
        for i in nums :
            if i in hash:
                hash[i]+=1

            else :
                hash[i]=1


        p = hash.get(0,0)
        for i in range(p):
                nums[i]=0

        q = hash.get(1,0) 
                
        for i in range (p,p+q):
                nums[i]=1

            
        r = hash.get(2,0) 
            
        for i in range(p+q,p+q+r):
                nums[i]=2

        