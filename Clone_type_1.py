# Function 1
def add_numbers(a, b):
    return a + b

# Function 1 (Exact Duplicate)
def add_numbers(a, b):
    return a + b

# Function 2
def multiply_numbers(x, y):
    return x * y

# Function 2 (Exact Duplicate)
def multiply_numbers(x, y):
    return x * y

# Function 3
def is_even(n):
    if n % 2 == 0:
        return True
    return False

# Function 3 (Exact Duplicate)
def is_even(n):
    if n % 2 == 0:
        return True
    return False

# Function 4
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Function 4 (Exact Duplicate)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

# Function 5
def add(a, b):
    return a + b
# Function 5 (Exact Duplicate)
def add(a, b): # second function
    return a + b

# Function 6
def find_max(a, b):
    if a > b:
        return a
    return b

# Function 6 (Exact Duplicate)
def find_max(a, b):
    if a > b:
        return a
    return b

# Function 7
def square(n):
    return n * n

# Function 7 (Exact Duplicate)
def square(n):
    return n * n

# Function 8
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

# Function 8 (Exact Duplicate)
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

# Function 9
def check_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Function 9 (Exact Duplicate)
def check_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Function 10
def sort_list(lst):
    return sorted(lst)

# Function 10 (Exact Duplicate)
def sort_list(lst):
    return sorted(lst)
# Function 11
def sum_list(lst):
    return sum(lst)

# Function 11 (Exact Duplicate)
def sum_list(lst):
    return sum(lst)

# Function 12
def is_palindrome(s):
    return s == s[::-1]

# Function 12 (Exact Duplicate)
def is_palindrome(s):
    return s == s[::-1]

# Function 13
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Function 13 (Exact Duplicate)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Function 14
def lcm(a, b):
    return abs(a * b) // gcd(a, b)

# Function 14 (Exact Duplicate)
def lcm(a, b):
    return abs(a * b) // gcd(a, b)

# Function 15
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Function 15 (Exact Duplicate)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Function 16
def capitalize_words(sentence):
    return " ".join(word.capitalize() for word in sentence.split())

# Function 16 (Exact Duplicate)
def capitalize_words(sentence):
    return " ".join(word.capitalize() for word in sentence.split())

# Function 17
def remove_duplicates(lst):
    return list(set(lst))

# Function 17 (Exact Duplicate)
def remove_duplicates(lst):
    return list(set(lst))

# Function 18
def count_words(sentence):
    return len(sentence.split())

# Function 18 (Exact Duplicate)
def count_words(sentence):
    return len(sentence.split())

# Function 19
def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Function 19 (Exact Duplicate)
def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Function 20
def find_min(lst):
    return min(lst)

# Function 20 (Exact Duplicate)
def find_min(lst):
    return min(lst)
# Function 21
def absolute_value(n):
    return abs(n)

# Function 21 (Exact Duplicate)
def absolute_value(n):
    return abs(n)

# Function 22
def power(base, exponent):
    return base ** exponent

# Function 22 (Exact Duplicate)
def power(base, exponent):
    return base ** exponent

# Function 23
def is_divisible(a, b):
    return a % b == 0

# Function 23 (Exact Duplicate)
def is_divisible(a, b):
    return a % b == 0

# Function 24
def square_root(n):
    return n ** 0.5

# Function 24 (Exact Duplicate)
def square_root(n):
    return n ** 0.5

# Function 25
def is_uppercase(s):
    return s.isupper()

# Function 25 (Exact Duplicate)
def is_uppercase(s):
    return s.isupper()

# Function 26
def is_lowercase(s):
    return s.islower()

# Function 26 (Exact Duplicate)
def is_lowercase(s):
    return s.islower()

# Function 27
def find_average(lst):
    return sum(lst) / len(lst) if lst else 0

# Function 27 (Exact Duplicate)
def find_average(lst):
    return sum(lst) / len(lst) if lst else 0

# Function 28
def count_occurrences(lst, value):
    return lst.count(value)

# Function 28 (Exact Duplicate)
def count_occurrences(lst, value):
    return lst.count(value)

# Function 29
def swap_values(a, b):
    return b, a

# Function 29 (Exact Duplicate)
def swap_values(a, b):
    return b, a

# Function 30
def check_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

# Function 30 (Exact Duplicate)
def check_anagram(s1, s2):
    return sorted(s1) == sorted(s2)
# Function 31
def reverse_list(lst):
    return lst[::-1]

# Function 31 (Exact Duplicate)
def reverse_list(lst):
    return lst[::-1]

# Function 32
def is_positive(n):
    return n > 0

# Function 32 (Exact Duplicate)
def is_positive(n):
    return n > 0

# Function 33
def is_negative(n):
    return n < 0

# Function 33 (Exact Duplicate)
def is_negative(n):
    return n < 0

# Function 34
def concat_strings(s1, s2):
    return s1 + s2

# Function 34 (Exact Duplicate)
def concat_strings(s1, s2):
    return s1 + s2

# Function 35
def mod_division(a, b):
    return a % b

# Function 35 (Exact Duplicate)
def mod_division(a, b):
    return a % b

# Function 36
def remove_spaces(s):
    return s.replace(" ", "")

# Function 36 (Exact Duplicate)
def remove_spaces(s):
    return s.replace(" ", "")

# Function 37
def cube(n):
    return n ** 3

# Function 37 (Exact Duplicate)
def cube(n):
    return n ** 3

# Function 38
def filter_even(lst):
    return [x for x in lst if x % 2 == 0]

# Function 38 (Exact Duplicate)
def filter_even(lst):
    return [x for x in lst if x % 2 == 0]

# Function 39
def filter_odd(lst):
    return [x for x in lst if x % 2 != 0]

# Function 39 (Exact Duplicate)
def filter_odd(lst):
    return [x for x in lst if x % 2 != 0]

# Function 40
def char_count(s):
    return {char: s.count(char) for char in set(s)}

# Function 40 (Exact Duplicate)
def char_count(s):
    return {char: s.count(char) for char in set(s)}

# Function 41
def first_element(lst):
    return lst[0] if lst else None

# Function 41 (Exact Duplicate)
def first_element(lst):
    return lst[0] if lst else None

# Function 42
def last_element(lst):
    return lst[-1] if lst else None

# Function 42 (Exact Duplicate)
def last_element(lst):
    return lst[-1] if lst else None

# Function 43
def list_length(lst):
    return len(lst)

# Function 43 (Exact Duplicate)
def list_length(lst):
    return len(lst)

# Function 44
def to_uppercase(s):
    return s.upper()

# Function 44 (Exact Duplicate)
def to_uppercase(s):
    return s.upper()

# Function 45
def to_lowercase(s):
    return s.lower()

# Function 45 (Exact Duplicate)
def to_lowercase(s):
    return s.lower()

# Function 46
def unique_elements(lst):
    return list(set(lst))

# Function 46 (Exact Duplicate)
def unique_elements(lst):
    return list(set(lst))

# Function 47
def sort_descending(lst):
    return sorted(lst, reverse=True)

# Function 47 (Exact Duplicate)
def sort_descending(lst):
    return sorted(lst, reverse=True)

# Function 48
def remove_punctuation(s):
    import string
    return s.translate(str.maketrans('', '', string.punctuation))

# Function 48 (Exact Duplicate)
def remove_punctuation(s):
    import string
    return s.translate(str.maketrans('', '', string.punctuation))

# Function 49
def middle_element(lst):
    return lst[len(lst) // 2] if lst else None

# Function 49 (Exact Duplicate)
def middle_element(lst):
    return lst[len(lst) // 2] if lst else None

# Function 50
def replace_char(s, old, new):
    return s.replace(old, new)

# Function 50 (Exact Duplicate)
def replace_char(s, old, new):
    return s.replace(old, new)
