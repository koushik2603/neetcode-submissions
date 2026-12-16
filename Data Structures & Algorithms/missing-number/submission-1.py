# class Solution:
#     def missingNumber(self, nums: List[int]) -> int:
#         for num1 in range(len(nums)):
#             for num2 in range(len(nums)):
#                 while num2-num1 == 1:
#                     continue
#                 return num2-num1-(num2//2)

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        for expected_num in range(len(nums) + 1):
            if expected_num not in nums:
                return expected_num
