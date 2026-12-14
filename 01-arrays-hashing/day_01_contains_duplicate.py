# Problem: Contains Duplicate (LeetCode 217)
# Time: O(n) | Space: O(n)

def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

print(contains_duplicate([1, 2, 3, 1]))
