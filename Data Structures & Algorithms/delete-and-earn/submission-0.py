class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        dp = [0] * (max(nums)+1)

        for num in nums:
            dp[num] += num

        first = dp[0]
        second = max(dp[0],dp[1])

        for i in range(2,len(dp)):
            curr = max(first + dp[i], second)

            first = second
            second = curr

        return second
