def plus_one(digits):
    i = len(digits) - 1
    digits[i] += 1
    while digits[i] == 10:
        digits[i] = 0
        i -= 1
        if i < 0:
            digits.insert(0, 1)
            break
        digits[i] += 1
    return digits
