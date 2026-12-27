class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:

        res = [0] * len(nums)

        n = len(nums)

        l = 0

        r , pos = n-1 , n-1

        while l <= r :

            left_sq = nums[l] * nums[l]

            right_sq = nums[r] * nums[r]

            if left_sq  > right_sq:

                res[pos] = left_sq

                l+=1

            else:
                res[pos] = right_sq

                r-=1

            pos-=1

        return res
        