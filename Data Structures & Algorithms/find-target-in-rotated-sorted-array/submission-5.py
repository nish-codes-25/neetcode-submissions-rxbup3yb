class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1

        while l<r:
            m = (l+r)//2
            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
        pivot = l

        def binary_search(start, end):
            while start<=end:
                mid = (start+end)//2
                if nums[mid] > target:
                    end = mid - 1
                elif nums[mid] < target:
                    start = mid + 1
                else:
                    return mid
            return -1

        res = binary_search(0, pivot-1)
        if res != -1:
            return res
        return binary_search(pivot, len(nums)-1)

