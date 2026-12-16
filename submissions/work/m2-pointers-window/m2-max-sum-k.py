def max_sum_subarray(nums, k):
    # Sum the first k items
    window = sum(nums[:k])
    best = window

    # Slide the window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]

        # Update maximum sum
        best = max(best, window)

    return best


# Test cases
print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
print(max_sum_subarray([2, 3, 4, 1, 5], 2))