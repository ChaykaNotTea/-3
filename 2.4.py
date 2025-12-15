def findK(nums, k):
    k = len(nums) - k
    def quick_select(l, r):
        pivot = nums[r]
        p = l
        for i in range(l, r):
            if nums[i] <= pivot:
                nums[p], nums[i] = nums[i], nums[p]
                p += 1
        nums[p], nums[r] = nums[r], nums[p]
        if p > k:
            return quick_select(l, p - 1)
        if p < k:
            return quick_select(p + 1, r)
        return nums[p]

    return quick_select(0, len(nums) - 1)
