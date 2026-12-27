class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left = 0
        right = len(numbers) - 1

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif numbers[left] + numbers[right] > target:
                right -= 1
            else:
                left += 1


        


























        # left = 0
        # right = len(numbers) - 1

        # while left <= right:
        #     mid = left + (right - left) // 2

        #     if numbers[left] + numbers[right] == target:
        #         return [left + 1, right + 1]

        #     elif numbers[left] + numbers[right] > target:

        #     else:
                


 



























        # for i in range(len(numbers)):
        #     left, right = i + 1, len(numbers) - 1
        #     tmp = target - numbers[i]
        #     while left <= right:
        #         mid = left + (right - left) // 2
        #         if numbers[mid] == tmp:
        #             return [i + 1, mid + 1]
        #         elif numbers[mid] < tmp:
        #             left = mid + 1
        #         else:
        #             right = mid - 1
        # return []

        # left = 0
        # right = len(numbers) - 1

        # while left < right:
        #     if numbers[left] + numbers[right] == target:
        #         return [left + 1, right + 1]
        #     elif numbers[left] + numbers[right] < target:
        #         left += 1
        #     else:
        #         right -= 1
        # return []















# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         left = 0
#         right = len(numbers) - 1
#         while left < right:
#             # mid = left + (right - left) // 2
#             # if numbers[mid]
#             if numbers[left] + numbers[right] == target:
#                 return [left + 1, right + 1]
#             elif numbers[left] + numbers[right] > target:
#                 right -= 1
#             else:
#                 left += 1
#         return []

