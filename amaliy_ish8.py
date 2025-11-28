def calculate_product(s):
    nums = s.split()
    if not nums:
        return 0
    p = 1
    for n in nums:
        p *= int(n)
    return p
