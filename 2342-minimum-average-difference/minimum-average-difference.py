class Solution:

  def minimumAverageDifference(self, nums: List[int]) -> int:
    n = len(nums)
    total_sum = sum(nums)
    left_sum = 0

    min_diff = float('inf')
    best_index = 0

    for i, num in enumerate(nums):
      left_sum += num
      right_sum = total_sum - left_sum

      left_avg = left_sum // (i + 1)

      if i == n - 1:
        right_avg = 0
      else:
        right_avg = right_sum // (n - 1 - i)

      diff = abs(left_avg - right_avg)

      if diff < min_diff:
        min_diff = diff
        best_index = i

    return best_index
