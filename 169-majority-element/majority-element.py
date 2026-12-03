# HASHING - DICT

# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         dict = {}
#         for i in nums:
#             if i in dict:
#                 dict[i]=dict[i]+1
            
#             else:
#                 dict[i]=1

#         for key,count in dict.items():
#             if count > len(nums)/2:
#                 return key

          
# ////////////////////////////////////////////////////////
            
#    Moore voting ALGORITHM
        
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        elem = 0

        for i in nums:
            if count == 0:
                elem = i

            if i == elem:      
                count += 1
            else:
                count -= 1

        return elem           
                

        


