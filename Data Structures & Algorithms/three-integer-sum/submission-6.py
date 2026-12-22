class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # 
        res = set()
        nums.sort()

        # -4 -1 -1 0 1 2

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    res.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    right -= 1
        return [list(triplet) for triplet in res]


            



        

        




















        # nums.sort()
        # n = len(nums)
        # res = []

        # for i in range(n - 2):
        #     if i > 0 and nums[i] == nums[i - 1]:
        #         continue
        #     left = i + 1
        #     right = len(nums) - 1

        #     while left < right:
        #         if nums[i] + nums[left] + nums[right] == 0:
        #             res.append([nums[i], nums[left], nums[right]])
        #             left += 1
        #             right -=1
        #         elif nums[i] + nums[left] + nums[right] > 0:
        #             right -= 1
        #         else:
        #             left += 1

        # return res



























        # nums.sort()

        # res = set()
        # for i in range(len(nums) - 2):
        #     left = i + 1
        #     right = len(nums) - 1

        #     while left < right:
        #         if nums[left] + nums[right] + nums[i] == 0:
        #             res.add((nums[left], nums[right], nums[i]))
        #             left += 1
        #             right -= 1
        #         elif nums[left] + nums[right] + nums[i] < 0:
        #             left += 1
        #         else:
        #             right -= 1
        # return [list(i) for i in res]


