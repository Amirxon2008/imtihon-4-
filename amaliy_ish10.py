def sum_odd_and_even(numbers):
    even_sum = 0
    odd_sum = 0
    for n in numbers:
        if n % 2 == 0:
            even_sum += n
        else:
            odd_sum += n
    return [even_sum, odd_sum]
