class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 2 or len(nums) == 1:
            return max(nums)

        first_house = nums[0]
        next_house = max(nums[0],nums[1])
        second_house = nums[1]
        next_house1 = max(nums[1],nums[2])

        for i in range(2,len(nums)-1):
            curr = max(first_house + nums[i], next_house)

            first_house = next_house
            next_house = curr

        for i in range(3, len(nums)):
            curr = max(second_house + nums[i], next_house1)
            second_house = next_house1
            next_house1 = curr

        return max(next_house, next_house1)