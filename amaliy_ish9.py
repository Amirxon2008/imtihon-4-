def count_unique_values(s):
    if not s.strip():
        return 0
    nums = list(map(int, s.split()))
    return len(set(nums))
