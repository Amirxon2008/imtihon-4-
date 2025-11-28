def reverse_integers(x):
    s = str(x).replace("-", "").replace("0", "")
    return int(s[::-1])
