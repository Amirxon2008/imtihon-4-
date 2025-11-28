def even_chars(s):
    return s[::2]

assert even_chars("Hello") == "Hlo"
assert even_chars("Python 3.13") == "Pto 1"
assert even_chars("") == ""
assert even_chars("a") == "a"
assert even_chars("abcd") == "ac"
assert even_chars("programming") == "pogami"
