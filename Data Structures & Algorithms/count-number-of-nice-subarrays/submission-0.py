class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        l = 0
        m = 0
        odd = 0
        ret = 0

        for i,n in enumerate(nums):
            odd += n % 2
            while odd > k:
                odd -= nums[l] % 2
                l += 1
                m = l
            if odd == k:
                while nums[m] % 2 == 0:
                    m += 1
                ret += m - l + 1


        return ret