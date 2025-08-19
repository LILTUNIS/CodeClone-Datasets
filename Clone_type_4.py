import collections
import math
import re
import statistics
from collections import Counter
from email.utils import parseaddr
from functools import lru_cache, reduce


# Pair 1: Compute the nth Fibonacci Number
# Implementation 1: Iterative dynamic programming approach
def fibonacci_iterative(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Implementation 2: Closed-form using Binet's formula
def fibonacci_binet(n):
    sqrt5 = math.sqrt(5)
    phi = (1 + sqrt5) / 2
    psi = (1 - sqrt5) / 2
    return int(round((phi ** n - psi ** n) / sqrt5))


# Pair 2: Calculate Factorial
# Implementation 1: Recursion
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

# Implementation 2: Using the gamma function from math module
def factorial_gamma(n):
    return int(math.gamma(n + 1))


# Pair 3: Check if a Number is Prime
# Implementation 1: Iterative trial division
def is_prime_loop(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Implementation 2: Recursive prime check
def is_prime_recursive(n, i=2):
    if n <= 1:
        return False
    if i > int(n**0.5):
        return True
    if n % i == 0:
        return False
    return is_prime_recursive(n, i + 1)


# Pair 4: Sorting a List of Numbers
# Implementation 1: Bubble sort algorithm
def bubble_sort(lst):
    arr = lst[:]  # Create a copy to avoid modifying the original list
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Implementation 2: Using Python's built-in sorted function
def sort_with_builtin(lst):
    return sorted(lst)


# Pair 5: Sum All Numbers in a List
# Implementation 1: Iterative summation using a loop
def sum_list_loop(lst):
    total = 0
    for num in lst:
        total += num
    return total

# Implementation 6: Recursive summation
def sum_list_recursive(lst):
    if not lst:
        return 0
    return lst[0] + sum_list_recursive(lst[1:])


def mod_exp_iterative(base, exp, mod):
    """Compute (base^exp) mod mod using an iterative approach."""
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result

# Implementation 6: Recursive fast exponentiation
def mod_exp_fast(base, exp, mod):
    """Compute (base^exp) mod mod using recursive fast exponentiation."""
    if exp == 0:
        return 1 % mod
    half = mod_exp_fast(base, exp // 2, mod)
    result = (half * half) % mod
    if exp % 2:
        result = (result * base) % mod
    return result


# Pair 7: Convert Hexadecimal String to Integer
# Implementation 1: Manual conversion
def hex_to_int_manual(hex_str):
    """Convert a hexadecimal string to an integer by manual parsing."""
    hex_str = hex_str.strip().lower()
    digits = "0123456789abcdef"
    result = 0
    for char in hex_str:
        result = result * 16 + digits.index(char)
    return result

# Implementation 2: Using built-in conversion
def hex_to_int_builtin(hex_str):
    """Convert a hexadecimal string to an integer using the built-in int() with base 16."""
    return int(hex_str, 16)


# Pair 8: Compute the Greatest Common Divisor (GCD)
# Implementation 1: Iterative Euclidean algorithm
def gcd_iterative(a, b):
    while b:
        a, b = b, a % b
    return a

# Implementation 2: Using prime factorization
def gcd_prime_factors(a, b):
    def prime_factors(n):
        factors = {}
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors[d] = factors.get(d, 0) + 1
                n //= d
            d += 1
        if n > 1:
            factors[n] = factors.get(n, 0) + 1
        return factors

    fa = prime_factors(abs(a))
    fb = prime_factors(abs(b))
    common = set(fa.keys()) & set(fb.keys())
    result = 1
    for p in common:
        result *= p ** min(fa[p], fb[p])
    return result


# Pair 9: Compute Exponentiation (Power Function)
# Implementation 1: Repeated multiplication in a loop
def power_iterative(base, exponent):
    result = 1
    for _ in range(exponent):
        result *= base
    return result

# Implementation 2: Using logarithms and the exponential function
def power_log_exp(base, exponent):
    return math.exp(exponent * math.log(base))


# Pair 10: Count Consonants in a String
# Implementation 1: Using regular expressions
def count_consonants_regex(s):
    """Count the number of consonants in the string using regex."""
    return len(re.findall(r'(?i)[bcdfghjklmnpqrstvwxyz]', s))

# Implementation 2: Using a loop and conditionals
def count_consonants_loop(s):
    """Count consonants by iterating through each character and checking membership."""
    vowels = set("aeiouAEIOU")
    count = 0
    for char in s:
        if char.isalpha() and char not in vowels:
            count += 1
    return count

# Pair 11: Sum of Squares of Even Numbers in a List
def sum_even_squares_comprehension(lst):
    """Sum the squares of even numbers using a list comprehension."""
    return sum(x * x for x in lst if x % 2 == 0)

def sum_even_squares_filter(lst):
    """Sum the squares of even numbers using filter and map."""
    evens = filter(lambda x: x % 2 == 0, lst)
    squares = map(lambda x: x * x, evens)
    return sum(squares)


# Pair 12: Character Frequency in a String
def char_frequency_loop(s):
    """Count frequency of each character using a manual loop."""
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

def char_frequency_counter(s):
    """Count frequency of each character using collections.Counter."""
    return dict(Counter(s))


# Pair 13: Merge Two Sorted Lists
def merge_sorted_two_pointers(lst1, lst2):
    """Merge two sorted lists using a two-pointer technique."""
    i, j = 0, 0
    merged = []
    while i < len(lst1) and j < len(lst2):
        if lst1[i] < lst2[j]:
            merged.append(lst1[i])
            i += 1
        else:
            merged.append(lst2[j])
            j += 1
    merged.extend(lst1[i:])
    merged.extend(lst2[j:])
    return merged

def merge_sorted_builtin(lst1, lst2):
    """Merge two sorted lists by concatenating and sorting."""
    return sorted(lst1 + lst2)


# Pair 14: Maximum Subarray Sum
def max_subarray_kadane(lst):
    """Find the maximum subarray sum using Kadane's algorithm."""
    if not lst:
        return 0
    max_current = max_global = lst[0]
    for num in lst[1:]:
        max_current = max(num, max_current + num)
        max_global = max(max_global, max_current)
    return max_global

def max_subarray_brute(lst):
    """Find the maximum subarray sum using a brute force approach."""
    if not lst:
        return 0
    n = len(lst)
    max_sum = lst[0]
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += lst[j]
            if current_sum > max_sum:
                max_sum = current_sum
    return max_sum


# Pair 15: Convert Binary String to Integer
def binary_to_int_builtin(binary_str):
    """Convert a binary string to an integer using the built-in int() with base 2."""
    return int(binary_str, 2)

def binary_to_int_manual(binary_str):
    """Convert a binary string to an integer by iterating through characters."""
    result = 0
    for char in binary_str:
        result = result * 2 + (1 if char == '1' else 0)
    return result


# Pair 16: Compute the n-th Root of a Number
def nth_root_power(x, n):
    """Calculate the n-th root using the exponentiation operator."""
    return x ** (1 / n)

def nth_root_exp_log(x, n):
    """Calculate the n-th root using math.exp and math.log."""
    return math.exp(math.log(x) / n)


# Pair 17: Manhattan Distance Between Two Points
# Implementation 1: Direct formula
def manhattan_distance_direct(x1, y1, x2, y2):
    """Calculate Manhattan distance using the absolute difference formula."""
    return abs(x2 - x1) + abs(y2 - y1)

# Implementation 2: Using lambda functions for abstraction
def manhattan_distance_lambda(x1, y1, x2, y2):
    """Calculate Manhattan distance by applying a lambda to compute differences."""
    diff = lambda a, b: abs(a - b)
    return diff(x1, x2) + diff(y1, y2)


# Pair 18: Compute the Median of a List of Numbers
def median_sort(lst):
    """Calculate the median by sorting the list."""
    if not lst:
        return None
    lst_sorted = sorted(lst)
    mid = len(lst_sorted) // 2
    if len(lst_sorted) % 2 == 1:
        return lst_sorted[mid]
    else:
        return (lst_sorted[mid - 1] + lst_sorted[mid]) / 2

def median_statistics(lst):
    """Calculate the median using the statistics.median function."""
    return statistics.median(lst) if lst else None


# Pair 19: Remove Whitespace from a String
def remove_whitespace_replace(s):
    """Remove all whitespace using multiple str.replace calls."""
    for ws in [' ', '\t', '\n', '\r']:
        s = s.replace(ws, '')
    return s

def remove_whitespace_regex(s):
    """Remove all whitespace using a regular expression."""
    return re.sub(r'\s+', '', s)


# Pair 20: Find the Mode of a List of Numbers
def mode_manual(lst):
    """Find the mode by manually counting frequencies in a dictionary."""
    if not lst:
        return None
    freq = {}
    for num in lst:
        freq[num] = freq.get(num, 0) + 1
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]
    return modes[0] if modes else None

def mode_counter(lst):
    """Find the mode using collections.Counter."""
    if not lst:
        return None
    counts = Counter(lst)
    max_count = max(counts.values())
    modes = [num for num, count in counts.items() if count == max_count]
    return modes[0] if modes else None


# Pair 21: Sum of a Geometric Series
def geometric_series_sum_iterative(a, r, n):
    """Compute the sum of a geometric series iteratively.
    a: first term, r: common ratio, n: number of terms."""
    total = 0
    term = a
    for _ in range(n):
        total += term
        term *= r
    return total


def geometric_series_sum_formula(a, r, n):
    """Compute the sum of a geometric series using the closed-form formula."""
    if r == 1:
        return a * n
    return a * (1 - r ** n) / (1 - r)


# Pair 22: Triangular Number Calculation
def triangular_number_loop(n):
    """Calculate the n-th triangular number by summing numbers iteratively."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def triangular_number_formula(n):
    """Calculate the n-th triangular number using the closed-form formula."""
    return n * (n + 1) // 2


# Pair 23: Rotate a Matrix 90 Degrees Clockwise
# Implementation 1: Transpose then reverse each row
def rotate_matrix_transpose(matrix):
    """Rotate a matrix 90° clockwise by transposing and reversing each row."""
    transposed = [list(row) for row in zip(*matrix)]
    return [row[::-1] for row in transposed]

# Implementation 2: Construct the rotated matrix using list comprehension
def rotate_matrix_comprehension(matrix):
    """Rotate a matrix 90° clockwise using list comprehension over indices."""
    if not matrix or not matrix[0]:
        return []
    nrows, ncols = len(matrix), len(matrix[0])
    return [[matrix[nrows - 1 - r][c] for r in range(nrows)] for c in range(ncols)]


# Pair 24: Reverse Word Order in a Sentence
def reverse_words_split(sentence):
    """Reverse the order of words in a sentence using split and join."""
    words = sentence.split()
    return ' '.join(words[::-1])


def reverse_words_regex(sentence):
    """Reverse the word order by extracting words via regex and joining them in reverse."""
    words = re.findall(r'\S+', sentence)
    return ' '.join(reversed(words))


# Pair 25: Intersection of Two Lists
def intersection_set(list1, list2):
    """Return the intersection of two lists using set intersection (order not preserved)."""
    return list(set(list1) & set(list2))


def intersection_ordered(list1, list2):
    """Return the intersection of two lists preserving the order from the first list."""
    result = []
    for item in list1:
        if item in list2 and item not in result:
            result.append(item)
    return result


# Pair 26: Word Frequency in a Sentence
def word_frequency_manual(sentence):
    """Count the frequency of each word by splitting the sentence and counting manually."""
    freq = {}
    words = sentence.split()
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def word_frequency_counter(sentence):
    """Count the frequency of each word using collections.Counter."""
    words = sentence.split()
    return dict(Counter(words))


# Pair 27: Compound Interest Calculation
def compound_interest_iterative(principal, rate, periods):
    """Calculate compound interest using an iterative compounding loop.
    principal: initial amount, rate: interest rate per period (decimal), periods: number of periods."""
    amount = principal
    for _ in range(periods):
        amount *= (1 + rate)
    return amount


def compound_interest_formula(principal, rate, periods):
    """Calculate compound interest using the closed-form formula."""
    return principal * ((1 + rate) ** periods)


# Pair 28: Check if a Number is a Power of Two
def is_power_of_two_iterative(n):
    """Determine if n is a power of two by iteratively dividing by 2."""
    if n <= 0:
        return False
    while n % 2 == 0:
        n //= 2
    return n == 1


def is_power_of_two_bitwise(n):
    """Determine if n is a power of two using a bitwise trick."""
    return n > 0 and (n & (n - 1)) == 0


# Pair 29: Area of a Triangle from Coordinates
def triangle_area_shoelace(x1, y1, x2, y2, x3, y3):
    """Calculate the area of a triangle using the shoelace formula."""
    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2


def triangle_area_cross_product(x1, y1, x2, y2, x3, y3):
    """Calculate the area of a triangle using the cross product of vectors.
    Computes vectors AB and AC and returns 0.5 * |AB x AC|."""
    ABx = x2 - x1
    ABy = y2 - y1
    ACx = x3 - x1
    ACy = y3 - y1
    return abs(ABx * ACy - ABy * ACx) / 2


    # Pair 30: Levenshtein Distance Between Two Strings
    def levenshtein_distance_dp(s, t):
        """Compute the Levenshtein distance using an iterative dynamic programming approach."""
        rows = len(s) + 1
        cols = len(t) + 1
        dp = [[0 for _ in range(cols)] for _ in range(rows)]

        for i in range(rows):
            dp[i][0] = i
        for j in range(cols):
            dp[0][j] = j

        for i in range(1, rows):
            for j in range(1, cols):
                cost = 0 if s[i - 1] == t[j - 1] else 1
                dp[i][j] = min(dp[i - 1][j] + 1,  # deletion
                            dp[i][j - 1] + 1,  # insertion
                            dp[i - 1][j - 1] + cost)  # substitution
        return dp[-1][-1]


    def levenshtein_distance_recursive(s, t):
        """Compute the Levenshtein distance using recursion with memoization."""

        @lru_cache(maxsize=None)
        def rec(i, j):
            if i == 0:
                return j
            if j == 0:
                return i
            cost = 0 if s[i - 1] == t[j - 1] else 1
            return min(rec(i - 1, j) + 1, rec(i, j - 1) + 1, rec(i - 1, j - 1) + cost)

        return rec(len(s), len(t))

    # Pair 31: Flatten a Nested List
    # Implementation 1: Recursion with a generator
    def flatten_recursive(nested):
        """Flatten a nested list using recursion (generator-based)."""
        for item in nested:
            if isinstance(item, list):
                yield from flatten_recursive(item)
            else:
                yield item


    # Implementation 2: Iterative approach using a stack
    def flatten_iterative(nested):
        """Flatten a nested list using an explicit stack."""
        result = []
        stack = [nested]
        while stack:
            current = stack.pop()
            if isinstance(current, list):
                stack.extend(reversed(current))
            else:
                result.append(current)
        return result


    # Pair 32: Dot Product of Two Lists
    # Implementation 1: Iterative approach using a loop
    def dot_product_loop(a, b):
        """Compute the dot product of two lists using iteration."""
        if len(a) != len(b):
            raise ValueError("Lists must have the same length")
        total = 0
        for i in range(len(a)):
            total += a[i] * b[i]
        return total


    # Implementation 2: Recursive approach
    def dot_product_recursive(a, b):
        """Compute the dot product of two lists using recursion."""
        if len(a) != len(b):
            raise ValueError("Lists must have the same length")
        if not a:
            return 0
        return a[0] * b[0] + dot_product_recursive(a[1:], b[1:])


    # Pair 33: Find the Second Largest Element in a List
    # Implementation 1: Sort and pick unique elements
    def second_largest_sort(lst):
        """Return the second largest element by sorting unique values."""
        unique = list(set(lst))
        if len(unique) < 2:
            return None
        unique.sort()
        return unique[-2]


    # Implementation 2: One-pass scan
    def second_largest_scan(lst):
        """Find the second largest element by scanning the list once."""
        if len(lst) < 2:
            return None
        first = second = -math.inf
        for num in lst:
            if num > first:
                second, first = first, num
            elif first > num > second:
                second = num
        return second if second != -math.inf else None


    # Pair 34: Shuffle a List Randomly
    # Implementation 1: Using the built-in random.shuffle
    def shuffle_list_builtin(lst):
        """Shuffle a list in-place using random.shuffle and return a copy."""
        temp = lst[:]
        random.shuffle(temp)
        return temp

    # Implementation 2: Manual Fisher–Yates shuffle
    def shuffle_list_fisher_yates(lst):
        """Shuffle a list using the Fisher–Yates algorithm (manual implementation)."""
        temp = lst[:]
        n = len(temp)
        for i in range(n - 1, 0, -1):
            j = random.randint(0, i)
            temp[i], temp[j] = temp[j], temp[i]
        return temp

    # Pair 35: Check if All Elements in a List are Unique
    # Implementation 1: Using a set for comparison
    def all_unique_set(lst):
        """Return True if all elements in lst are unique using set comparison."""
        return len(lst) == len(set(lst))

    # Implementation 2: Sorting the list and checking adjacent elements
    def all_unique_sorted(lst):
        """Return True if all elements are unique by sorting and comparing neighbors."""
        if not lst:
            return True
        sorted_lst = sorted(lst)
        for i in range(len(sorted_lst) - 1):
            if sorted_lst[i] == sorted_lst[i + 1]:
                return False
        return True

    # Pair 36: Convert a List of Integers to a Binary String
    # Implementation 1: Using format() and join
    def list_to_binary_format(lst):
        """Convert a list of integers to a concatenated binary string using format()."""
        return ''.join(format(num, 'b') for num in lst)


    # Implementation 2: Using bin() and string slicing
    def list_to_binary_bin(lst):
        """Convert a list of integers to a binary string using bin() and slicing off the prefix."""
        return ''.join(bin(num)[2:] for num in lst)


        # Pair 37: Compute Modular Inverse (Assuming m is prime for Fermat's method)
    # Implementation 1: Extended Euclidean Algorithm
    def modular_inverse_ext(a, m):
        """Compute the modular inverse using the Extended Euclidean Algorithm."""
        def egcd(a, b):
            if b == 0:
                return a, 1, 0
            gcd, x, y = egcd(b, a % b)
            return gcd, y, x - (a // b) * y
        gcd, x, _ = egcd(a, m)
        if gcd != 1:
            raise ValueError("Inverse does not exist")
        return x % m

    # Implementation 2: Fermat's Little Theorem (m must be prime)
    def modular_inverse_fermat(a, m):
        """Compute the modular inverse using Fermat's little theorem."""
        if math.gcd(a, m) != 1:
            raise ValueError("Inverse does not exist")
        return mod_exp_iterative(a, m - 2, m)

    # Pair 38: Evaluate a Polynomial at a Given Point
    # Implementation 1: Horner's method for efficient evaluation
    def evaluate_poly_horner(coeffs, x):
        """Evaluate a polynomial at x using Horner's method.
        coeffs is a list of coefficients ordered from highest to lowest degree."""
        result = 0
        for coeff in coeffs:
            result = result * x + coeff
        return result

    # Implementation 2: Naive method using explicit power computation
    def evaluate_poly_naive(coeffs, x):
        """Evaluate a polynomial at x by summing each term computed with exponentiation.
        coeffs is ordered from highest to lowest degree."""
        n = len(coeffs)
        result = 0
        for i, coeff in enumerate(coeffs):
            power = n - 1 - i
            result += coeff * (x ** power)
        return result


    # Pair 39: Generate All Primes Up to n
    # Implementation 1: Sieve of Eratosthenes
    def sieve_primes(n):
        """Generate primes up to n using the Sieve of Eratosthenes."""
        if n < 2:
            return []
        sieve = [True] * (n + 1)
        sieve[0:2] = [False, False]
        for i in range(2, int(n ** 0.5) + 1):
            if sieve[i]:
                for j in range(i * i, n + 1, i):
                    sieve[j] = False
        return [i for i, is_prime in enumerate(sieve) if is_prime]


    # Implementation 2: Trial Division for each number
    def trial_division_primes(n):
        """Generate primes up to n using trial division."""

        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True

        return [num for num in range(2, n + 1) if is_prime(num)]


    # Pair 40: Calculate the Harmonic Mean of a List of Numbers
    # Implementation 1: Using an iterative loop
    def harmonic_mean_loop(lst):
        """Compute the harmonic mean using an iterative approach."""
        if not lst:
            return None
        reciprocal_sum = 0
        for x in lst:
            if x == 0:
                raise ValueError("Elements must be non-zero")
            reciprocal_sum += 1 / x
        return len(lst) / reciprocal_sum


    # Implementation 2: Using reduce to sum reciprocals
    def harmonic_mean_reduce(lst):
        """Compute the harmonic mean using reduce for summing reciprocals."""
        if not lst:
            return None
        if any(x == 0 for x in lst):
            raise ValueError("Elements must be non-zero")
        reciprocal_sum = reduce(lambda acc, x: acc + 1 / x, lst, 0)
        return len(lst) / reciprocal_sum


        # Pair 41: Count Occurrences of a Substring in a String
        def count_substring_builtin(s, sub):
            """Count occurrences of 'sub' in 's' using the built-in count method."""
            return s.count(sub)


        def count_substring_regex(s, sub):
            """Count occurrences of 'sub' in 's' using regular expressions."""
            pattern = re.escape(sub)
            return len(re.findall(pattern, s))


            # Pair 42: Compute the n-th Fibonacci Number Using Two Different Algorithms
    # Implementation 1: Matrix Exponentiation
    def fibonacci_matrix(n):
        """Compute the n-th Fibonacci number using matrix exponentiation."""
        if n <= 0:
            return 0
        def matrix_mult(A, B):
            return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                    [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]
        def matrix_power(M, p):
            if p == 1:
                return M
            half = matrix_power(M, p // 2)
            full = matrix_mult(half, half)
            if p % 2:
                full = matrix_mult(full, M)
            return full
        M = [[1, 1], [1, 0]]
        result_matrix = matrix_power(M, n - 1)
        return result_matrix[0][0]

    # Implementation 2: Fast Doubling Algorithm
    def fibonacci_fast_doubling(n):
        """Compute the n-th Fibonacci number using the fast doubling algorithm."""
        def fib_pair(k):
            if k == 0:
                return (0, 1)
            a, b = fib_pair(k // 2)
            c = a * ((2 * b) - a)
            d = a * a + b * b
            if k % 2 == 0:
                return (c, d)
            else:
                return (d, c + d)
        return fib_pair(n)[0]



        # Pair 43: Convert a List of Floats to Integers by Rounding
        def round_floats_list(lst):
            """Convert a list of floats to integers by rounding, using list comprehension."""
            return [int(round(x)) for x in lst]


        def round_floats_map(lst):
            """Convert a list of floats to integers by rounding, using map and lambda."""
            return list(map(lambda x: int(round(x)), lst))


        # Pair 44: Check if Two Strings are Anagrams
        def are_anagrams_sort(s1, s2):
            """Check if s1 and s2 are anagrams by sorting and comparing."""
            return sorted(s1.replace(" ", "").lower()) == sorted(s2.replace(" ", "").lower())


        def are_anagrams_counter(s1, s2):
            """Check if s1 and s2 are anagrams using collections.Counter."""
            return collections.Counter(s1.replace(" ", "").lower()) == collections.Counter(s2.replace(" ", "").lower())


        # Pair 45: Merge Two Dictionaries by Summing Values for Common Keys
        def merge_dicts_sum_iter(dict1, dict2):
            """Merge two dictionaries by summing values for common keys using iteration."""
            merged = {}
            all_keys = set(dict1.keys()) | set(dict2.keys())
            for key in all_keys:
                merged[key] = dict1.get(key, 0) + dict2.get(key, 0)
            return merged


        def merge_dicts_sum_counter(dict1, dict2):
            """Merge two dictionaries by summing values using collections.Counter."""
            return dict(collections.Counter(dict1) + collections.Counter(dict2))


        # Pair 46: Validate an Email Address
        def is_valid_email_regex(email):
            """Validate an email address using a regex pattern."""
            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            return bool(re.match(pattern, email))


        def is_valid_email_parse(email):
            """Validate an email address using email.utils.parseaddr."""
            return '@' in parseaddr(email)[1]


        # Pair 47: Find the Longest Common Prefix in a List of Strings
        def longest_common_prefix_char(strings):
            """Find longest common prefix by comparing characters one by one."""
            if not strings:
                return ""
            prefix = ""
            for i in range(min(len(s) for s in strings)):
                char = strings[0][i]
                if all(s[i] == char for s in strings):
                    prefix += char
                else:
                    break
            return prefix


        def longest_common_prefix_sort(strings):
            """Find longest common prefix by sorting and comparing first and last strings."""
            if not strings:
                return ""
            sorted_strings = sorted(strings)
            first, last = sorted_strings[0], sorted_strings[-1]
            i = 0
            while i < len(first) and i < len(last) and first[i] == last[i]:
                i += 1
            return first[:i]


        # Pair 48: Convert Roman Numeral to Integer
        def roman_to_int_left_to_right(s):
            """Convert Roman numeral to integer by scanning left-to-right."""
            roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
            total = 0
            i = 0
            while i < len(s):
                if i + 1 < len(s) and roman_map[s[i]] < roman_map[s[i + 1]]:
                    total += roman_map[s[i + 1]] - roman_map[s[i]]
                    i += 2
                else:
                    total += roman_map[s[i]]
                    i += 1
            return total


        def roman_to_int_right_to_left(s):
            """Convert Roman numeral to integer by scanning right-to-left."""
            roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
            total = 0
            prev = 0
            for char in reversed(s):
                value = roman_map[char]
                if value < prev:
                    total -= value
                else:
                    total += value
                prev = value
            return total


        # Pair 49: Convert Integer to Roman Numeral
        def int_to_roman_greedy(num):
            """Convert an integer to a Roman numeral using a greedy algorithm."""
            val = [
                1000, 900, 500, 400,
                100, 90, 50, 40,
                10, 9, 5, 4,
                1
            ]
            syms = [
                "M", "CM", "D", "CD",
                "C", "XC", "L", "XL",
                "X", "IX", "V", "IV",
                "I"
            ]
            roman = ""
            for i, v in enumerate(val):
                while num >= v:
                    roman += syms[i]
                    num -= v
            return roman


        def int_to_roman_recursive(num):
            """Convert an integer to a Roman numeral using recursion."""
            roman_map = [
                (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
                (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
                (1, "I")
            ]
            if num == 0:
                return ""
            for value, symbol in roman_map:
                if num >= value:
                    return symbol + int_to_roman_recursive(num - value)
            return ""  # Should never be reached


        # Pair 50: Validate a Credit Card Number Using Luhn Algorithm
        def luhn_check_loop(card_number):
            """Validate a credit card number using the Luhn algorithm with a loop."""
            digits = [int(d) for d in str(card_number)]
            checksum = 0
            reverse_digits = digits[::-1]
            for i, d in enumerate(reverse_digits):
                if i % 2 == 1:
                    d *= 2
                    if d > 9:
                        d -= 9
                checksum += d
            return checksum % 10 == 0


        def luhn_check_comprehension(card_number):
            """Validate a credit card number using the Luhn algorithm with list comprehension."""
            digits = [int(d) for d in str(card_number)]
            reverse_digits = digits[::-1]
            transformed = [
                (d * 2 - 9) if (i % 2 == 1 and d * 2 > 9) else (d * 2 if i % 2 == 1 else d)
                for i, d in enumerate(reverse_digits)
            ]
            return sum(transformed) % 10 == 0