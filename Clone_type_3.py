# Function Pair 1: Statement Reordering & Variable Change
def add_numbers(a, b):
    result = a + b
    print("Addition completed")
    return result

def sum_numbers(x, y):  # Renamed function and parameters
    print("Addition completed")  # Reordered statement
    return x + y  # Maintains structure but changed parameter names

# Function Pair 2: Loop Type Change
def multiply_values(a, b):
    result = 0
    for _ in range(b):
        result += a
    return result

def product_values(x, y):  # Renamed function and parameters
    result = sum(x for _ in range(y))  # Changed from explicit loop to sum() with generator
    return result

# Function Pair 3: Condition Change (Explicit vs. Implicit)
def check_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

def is_even(number):  # Renamed function and parameter
    return number % 2 == 0  # Removed explicit condition

# Function Pair 4: Logical Operator Change
def find_maximum(a, b):
    if a > b:
        return a
    else:
        return b

def max_value(x, y):  # Renamed function and parameters
    return y if not (x > y) else x  # Changed logic by negating condition

# Function Pair 5: Loop Change (For-loop to While-loop)
def reverse_string(s):
    result = ""
    for char in s:
        result = char + result
    return result

def string_reversal(text):  # Renamed function and parameter
    result = ""
    i = len(text) - 1
    while i >= 0:
        result += text[i]
        i -= 1
    return result

# Function Pair 6: Recursion Modification
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def compute_factorial(num):  # Renamed function and parameter
    return (lambda x: 1 if x == 0 else x * compute_factorial(x - 1))(num)  # Used lambda

# Function Pair 7: Changed Iteration Mechanism
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

def vowel_count(text):  # Renamed function and parameter
    return sum(1 for ch in text if ch.lower() in "aeiou")  # Changed loop to list comprehension

# Function Pair 8: Prime Check Optimization
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_check(number):  # Renamed function and parameter
    if number in (0, 1):  # Modified condition
        return False
    return all(number % i != 0 for i in range(2, int(number ** 0.5) + 1))  # Used list comprehension

# Function Pair 9: Variable Renaming + Logic Adjustment
def fibonacci(n):
    sequence = [0, 1]
    for _ in range(2, n + 1):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[n]


def fibonacci_sequence(index):  # Renamed function and parameter
    numbers = [0, 1]
    while len(numbers) <= index:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers[index]


# Function Pair 10: Power Calculation Refactor
def calculate_power(base, exponent):
    return base ** exponent

def power_function(b, e):  # Renamed function and parameters
    return pow(b, e)  # Used built-in pow() function

# Function Pair 11: String Concatenation Change
def greet(name):
    return "".join(["Hello, ", name, "!"])

def say_hello(person):  # Renamed function and parameter
    parts = ["Hello, ", person, "!"]
    return "".join(parts)


# Function Pair 12: Sorting Algorithm Change
def sort_numbers(arr):
    return sorted(arr)

def order_numbers(lst):  # Renamed function and parameter
    lst.sort()  # Used in-place sorting
    return lst

# Function Pair 13: Swapping Variables
def swap(a, b):
    temp = a
    a = b
    b = temp
    return a, b

def swap_values(x, y):  # Renamed function and parameter
    return y, x  # Used tuple unpacking instead of temp variable

# Function Pair 14: Dictionary Lookup vs. If-Else
def get_month_days(month):
    if month == "February":
        return 28
    elif month in ["April", "June", "September", "November"]:
        return 30
    else:
        return 31

def month_days(m):  # Renamed function and parameter
    days = {"February": 28, "April": 30, "June": 30, "September": 30, "November": 30}
    return days.get(m, 31)  # Used dictionary lookup

# Function Pair 15: Function Calling Modification
def square(n):
    return n * n

def square_value(num):  # Renamed function and parameter
    return pow(num, 2)  # Used pow() instead of multiplication

# Function Pair 16: Recursive vs Iterative Fibonacci
def fibonacci_recursive(n, memo={0: 0, 1: 1}):
    if n not in memo:
        memo[n] = fibonacci_recursive(n - 1, memo) + fibonacci_recursive(n - 2, memo)
    return memo[n]

def fibonacci_iterative(n):
    memo = {0: 0, 1: 1}
    for i in range(2, n + 1):
        memo[i] = memo[i - 1] + memo[i - 2]
    return memo[n]


# Function Pair 17: Sum Calculation Method Change
def sum_list(lst):
    total = 0
    for num in lst:
        total += num
    return total

def sum_values(values):  # Renamed function and parameter
    return sum(values)  # Used built-in sum()

# Function Pair 18: Map vs Loop
def square_list(nums):
    squared = []
    for n in nums:
        squared.append(n * n)
    return squared

def squared_numbers(values):  # Renamed function and parameter
    return list(map(lambda x: x * x, values))  # Used map() with lambda

# Function Pair 19: While vs For Loop
def count_down(n):
    while n > 0:
        print(n)
        n -= 1

def countdown_loop(x):  # Renamed function and parameter
    for i in range(x, 0, -1):
        print(i)  # Used for-loop instead of while-loop

# Function Pair 20: List Comprehension vs Loop
def double_values(nums):
    result = []
    for num in nums:
        result.append(num * 2)
    return result

def double_list(lst):  # Renamed function and parameter
    return [n * 2 for n in lst]  # Used list comprehension

import math

# Function Pair 1: Average Calculation
def average_list(lst):
    """Calculate the average of a list of numbers using basic arithmetic."""
    if not lst:
        return None
    return sum(lst) / len(lst)

def list_average(numbers):
    """Compute the average; returns None for an empty list."""
    return sum(numbers) / len(numbers) if numbers else None


# Function Pair 2: Palindrome Check
def is_palindrome(s):
    """Return True if the string is a palindrome (case-sensitive)."""
    return s == s[::-1]

def check_palindrome(text):
    """Check if text is a palindrome by ignoring case and spaces."""
    cleaned = "".join(text.lower().split())
    return cleaned == cleaned[::-1]


# Function Pair 3: Celsius to Fahrenheit Conversion
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_conversion(temp_c):
    """Convert temperature in Celsius to Fahrenheit using a different parameter name."""
    return (temp_c * 9/5) + 32


# Function Pair 4: List Length Calculation
def list_length(lst):
    """Determine the length of a list by manually counting."""
    count = 0
    for _ in lst:
        count += 1
    return count

def count_elements(items):
    """Return the number of elements in the list using built-in len()."""
    return len(items)


# Function Pair 5: Minimum of Two Numbers
def min_value(a, b):
    """Return the minimum of two numbers using an if-else structure."""
    if a < b:
        return a
    else:
        return b

def smallest(x, y):
    """Return the smaller number using a ternary operator."""
    return x if x < y else y


# Function Pair 6: Iterative Exponentiation
def power_iterative(base, exponent):
    """Compute exponentiation by multiplying in a loop."""
    result = 1
    for _ in range(exponent):
        result *= base
    return result

def exp_by_loop(b, e):
    """Calculate power using a while-loop."""
    result = 1
    while e > 0:
        result *= b
        e -= 1
    return result


# Function Pair 7: Greatest Common Divisor (GCD)
def compute_gcd(a, b):
    """Return the GCD of a and b using Euclid's algorithm."""
    while b:
        a, b = b, a % b
    return a

def gcd_value(x, y):
    """Recursively compute the GCD of two numbers."""
    return x if y == 0 else gcd_value(y, x % y)


# Function Pair 8: Least Common Multiple (LCM)
def compute_lcm(a, b):
    """Compute the LCM using the GCD."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // compute_gcd(a, b)

def lcm_value(x, y):
    """Calculate the LCM by reusing the recursive GCD."""
    if x == 0 or y == 0:
        return 0
    return abs(x * y) // gcd_value(x, y)


# Function Pair 9: Perfect Square Check
def is_perfect_square(n):
    """Return True if n is a perfect square."""
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n

def perfect_square(number):
    """Check if a number is a perfect square using math.sqrt."""
    if number < 0:
        return False
    sq = math.sqrt(number)
    return sq.is_integer()


# Function Pair 10: Word Count in a Sentence
def count_words(sentence):
    """Count the number of words in a sentence by splitting on whitespace."""
    return len(sentence.split())

def word_count(text):
    """Return the number of words using a list comprehension filter."""
    words = [word for word in text.split() if word]
    return len(words)


# Function Pair 11: Reverse a List
def reverse_list(lst):
    """Return a new list that is the reverse of the input list using slicing."""
    return lst[::-1]

def list_reversal(items):
    """Reverse a list by using the built-in reversed() function."""
    return list(reversed(items))


# Function Pair 12: Merge Two Lists
def merge_lists(list1, list2):
    """Merge two lists by concatenation."""
    return list1 + list2

def combine_lists(first, second):
    """Combine two lists by extending the first list into a new list."""
    merged = first.copy()
    merged.extend(second)
    return merged


# Function Pair 13: Remove Duplicates from a List
def remove_duplicates(lst):
    """Return a new list with duplicates removed while preserving order."""
    unique = []
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique

def unique_elements(values):
    """Eliminate duplicates using a loop and checking membership."""
    seen = []
    for v in values:
        if v not in seen:
            seen.append(v)
    return seen


# Function Pair 14: Convert List of Strings to Uppercase
def uppercase_list(lst):
    """Convert each string in the list to uppercase using list comprehension."""
    return [s.upper() for s in lst]

def to_uppercase(strings):
    """Convert a list of strings to uppercase using map with lambda."""
    return list(map(lambda s: s.upper(), strings))


# Function Pair 15: Sum of Digits of a Number
def sum_digits(n):
    total = 0
    for digit in str(abs(n)):
        total += int(digit)
    return total

def digits_sum(number):
    def helper(num):
        if num == 0:
            return 0
        return (num % 10) + helper(num // 10)
    return helper(abs(number))



# Function Pair 16: Area of a Circle
def circle_area(radius):
    """Calculate the area of a circle given its radius."""
    return math.pi * (radius ** 2)

def area_circle(r):
    """Return the circle's area using pow() for exponentiation."""
    return math.pi * pow(r, 2)


# Function Pair 17: Circumference of a Circle
def circle_circumference(radius):
    return math.tau * (radius / 2)


def circumference_circle(r):
    return sum([math.pi * r, math.pi * r])



# Function Pair 18: Convert Seconds to Hours, Minutes, Seconds
def seconds_to_time(seconds):
    """Convert seconds into a tuple of (hours, minutes, seconds)."""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return hours, minutes, secs

def convert_seconds(total_seconds):
    """Return hours, minutes, and seconds calculated from total seconds."""
    h = total_seconds // 3600
    m = (total_seconds - h * 3600) // 60
    s = total_seconds - h * 3600 - m * 60
    return h, m, s


# Function Pair 19: Sort a Dictionary by Key
def sort_dict_by_key(d):
    """Return a new dictionary sorted by its keys."""
    return dict(sorted(d.items()))

def order_dictionary(dict_obj):
    """Sort dictionary items by key and reconstruct a dictionary."""
    sorted_items = sorted(dict_obj.items(), key=lambda item: item[0])
    return {key: value for key, value in sorted_items}


# Function Pair 20: Merge Two Dictionaries
def merge_dictionaries(dict1, dict2):
    """Merge two dictionaries using dictionary unpacking."""
    return {**dict1, **dict2}

def combine_dicts(d1, d2):
    """Merge two dictionaries using the update() method on a copy."""
    merged = d1.copy()
    merged.update(d2)
    return merged

# Function Pair 21: Sum of Odd Numbers in a List
def sum_odds_loop(lst):
    total = 0
    for num in lst:
        if num % 2 != 0:
            total += num
    return total

def sum_odds_filter(lst):
    return sum(filter(lambda x: x % 2 != 0, lst))


# Function Pair 22: Find the Longest Word in a Sentence
def longest_word_max(sentence):
    words = sentence.split()
    return max(words, key=len) if words else ""

def longest_word_loop(sentence):
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


# Function Pair 23: Product of List Numbers
def product_loop(lst):
    result = 1
    for num in lst:
        result *= num
    return result

from functools import reduce
def product_reduce(lst):
    return reduce(lambda x, y: x * y, lst, 1)


# Function Pair 24: Count Occurrences of an Element in a List
def count_occurrences_loop(lst, target):
    count = 0
    for item in lst:
        if item == target:
            count += 1
    return count

def count_occurrences_builtin(lst, target):
    return lst.count(target)


# Function Pair 25: Check if All Numbers are Positive
def all_positive_loop(lst):
    for num in lst:
        if num <= 0:
            return False
    return True

def all_positive_all(lst):
    return all(num > 0 for num in lst)


# Function Pair 26: Convert List of Integers to a String with Separator
def list_to_string_loop(lst, sep=","):
    result = ""
    for i, num in enumerate(lst):
        result += str(num)
        if i < len(lst) - 1:
            result += sep
    return result

def list_to_string_join(lst, sep=","):
    return sep.join(str(num) for num in lst)


# Function Pair 27: Find the Index of an Element in a List
def find_index_loop(lst, target):
    for i, value in enumerate(lst):
        if value == target:
            return i
    return -1

def find_index_builtin(lst, target):
    try:
        return lst.index(target)
    except ValueError:
        return -1


# Function Pair 28: Generate a List of Even Numbers Up to n
def even_numbers_loop(n):
    evens = []
    for num in range(n + 1):
        if num % 2 == 0:
            evens.append(num)
    return evens

def even_numbers_comprehension(n):
    return [num for num in range(n + 1) if num % 2 == 0]


# Function Pair 29: Sum of Squares of Numbers in a List
def sum_squares_loop(lst):
    total = 0
    for num in lst:
        total += num * num
    return total

def sum_squares_gen(lst):
    return sum(num * num for num in lst)


# Function Pair 30: Determine if a Year is a Leap Year
def is_leap_year_nested(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

def is_leap_year_condensed(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
