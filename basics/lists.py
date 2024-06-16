nums = [4, 1, 7, 1, 3, 9, 3]
print("raw", nums)
print("sorted", sorted(nums))
print("unique keep order", list(dict.fromkeys(nums)))
print("evens", [n for n in nums if n % 2 == 0])
print("squares", [n * n for n in nums])

window = nums[1:5]
print("slice", window)
print("reversed", list(reversed(nums)))

pairs = [(n, n * n) for n in nums]
print("pairs", pairs)
