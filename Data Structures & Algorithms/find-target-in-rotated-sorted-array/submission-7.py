class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        if nums[0] < nums[-1]:
            r = 0
        else:
            l = 0
            r = n - 1
            while l < r:
                m = (l+r) // 2
                if nums[m] > nums[r]:
                    l = m + 1
                else:
                    r = m

        min_i = r

        if nums[min_i] <= target <= nums[-1]:
            l, r = min_i, n - 1
        else:
            l, r = 0, min_i - 1
        
        while l <= r:
            m = (l+r) // 2
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        
        return -1
