class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            if target - nums[i] in hashmap:

                return [hashmap[target - nums[i]], i]
            else:
                hashmap[nums[i]] = i
        return None



        # left = 0
        # right = len(nums) - 1

        # while left < right:
        #     curr_sum = nums[left] + nums[right]

        #     if curr_sum == target:
        #         return [left, right]
        #     elif curr_sum < target:
        #         left += 1
        #     else:
        #         right -= 1