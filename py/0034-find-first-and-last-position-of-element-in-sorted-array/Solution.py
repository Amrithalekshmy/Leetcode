class Solution:

  def searchRange(self, nums: list[int], target: int) -> list[int]:
    ind1 = -1
    ind2 = -1
    l, r = 0, len(nums) - 1
    while l <= r:
      mid = (l + r) // 2
      if nums[mid] == target:
        ind1 = mid
        r = mid - 1
      elif nums[mid] < target:
        l = mid + 1
      else:
        r = mid - 1
    if ind1 == -1:
      return [-1, -1]
    l, r = ind1, len(nums) - 1
    while l <= r:
      mid = (l + r) // 2
      if nums[mid] == target:
        ind2 = mid
        l = mid + 1
      elif nums[mid] < target:
        l = mid + 1
      else:
        r = mid - 1

    return [ind1, ind2]