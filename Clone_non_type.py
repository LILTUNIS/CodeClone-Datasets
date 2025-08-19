def greet(name: str) -> str:
    """
    Returns a greeting message for the given name.
    """
    return f"Hello, {name}!"

def multiply_by_two(x: int) -> int:
    """
    Multiplies an integer by 2.
    """
    return x * 2
# Pair 1
# These functions handle different string messages.

def generate_primes(n: int) -> list[int]:
    """
    Generates a list of prime numbers up to n.
    """
    primes = []
    for num in range(2, n + 1):
        if all(num % p != 0 for p in primes):
            primes.append(num)
    return primes



def add_three(x: int) -> int:
    """
    Adds 3 to an integer.
    """
    return x + 3

# Pair 2
# They perform distinct arithmetic operations.


def sum_of_squares(numbers: list[int]) -> int:
    """
    Returns the sum of squares of a list of integers.
    """
    return sum(n * n for n in numbers)

def print_names(names: list[str]) -> None:
    """
    Prints each name in the list on a new line.
    """
    for name in names:
        print(name)

# Pair 3: sum_of_squares & difference_of_squares
# Both involve squares but differ in usage and parameters.

def farewell(name: str) -> str:
    """
    Returns a farewell message for the given name.
    """
    return f"Goodbye, {name}!"


def fibonacci(n: int) -> list[int]:
    """
    Generates the Fibonacci sequence up to n elements.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

# Pair 4: generate_primes & fibonacci
# Both generate sequences but use different logic and have different outputs.
def square_root_approx(x: float) -> float:
    """
    Approximates the square root of a number using a simple iteration.
    """
    guess = x / 2.0 if x != 0 else 0
    for _ in range(10):
        guess = (guess + x / guess) / 2
    return guess

def sort_names(names: list[str]) -> list[str]:
    """
    Returns a sorted copy of a list of names.
    """
    return sorted(names)



# Pair 5: sort_names & print_names
# One returns a sorted list; the other prints elements without returning anything.


def read_file(file_path: str) -> str:
    """
    Reads and returns the content of a file.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def remove_duplicates(items: list) -> list:
    """
    Returns a list without duplicate elements.
    """
    seen = set()
    unique_items = []
    for item in items:
        if item not in seen:
            unique_items.append(item)
            seen.add(item)
    return unique_items

# Pair 6: read_file & write_file
# They both deal with file I/O but do opposite tasks.

def difference_of_squares(a: int, b: int) -> int:
    """
    Returns the difference between squares of two integers.
    """
    return a * a - b * b

def calculate_average(numbers: list[float]) -> float:
    """
    Calculates the average of a list of floats.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
# Pair 7: square_root_approx & is_perfect_square
# One approximates square roots, the other checks for perfect squares in an integer sense.


def get_vowels(text: str) -> list[str]:
    """
    Returns a list of vowels found in the input text.
    """
    vowels = "aeiouAEIOU"
    return [char for char in text if char in vowels]


def merge_lists(list_a: list, list_b: list) -> list:
    """
    Merges two lists into one.
    """
    return list_a + list_b



# Pair 8: get_vowels & reverse_words
# They manipulate strings differently (extract vowels vs. reverse word order).
def reverse_words(text: str) -> str:
    """
    Reverses the order of words in a string.
    """
    return " ".join(text.split()[::-1])

def write_file(file_path: str, content: str) -> None:
    """
    Writes the given content to a file.
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

# Pair 9: remove_duplicates & merge_lists
# They perform distinct operations on lists.


def is_perfect_square(x: int) -> bool:
    """
    Checks if an integer is a perfect square.
    """
    if x < 0:
        return False
    root = int(x**0.5)
    return root * root == x


def filter_negative(numbers: list[float]) -> list[float]:
    """
    Returns a new list containing only non-negative numbers.
    """
    return [num for num in numbers if num >= 0]

# Pair 10: Temperature Conversions
def find_maximum(numbers: list[float]) -> float:
    """
    Finds the maximum number in a list.
    """
    if not numbers:
        raise ValueError("Empty list has no maximum.")
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

def convert_fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    Converts Fahrenheit to Celsius.
    """
    return (fahrenheit - 32) * 5/9


# Pair 11: List Extremes
def count_words(text: str) -> int:
    """
    Counts the number of words in a string.
    """
    return len(text.split())

def find_minimum(numbers: list[float]) -> float:
    """
    Finds the minimum number in a list.
    """
    if not numbers:
        raise ValueError("Empty list has no minimum.")
    min_num = numbers[0]
    for num in numbers:
        if num < min_num:
            min_num = num
    return min_num


# Pair 12: String Analysis
def convert_celsius_to_fahrenheit(celsius: float) -> float:
    """
    Converts Celsius to Fahrenheit.
    """
    return (celsius * 9/5) + 32

def count_characters(text: str) -> int:
    """
    Counts the number of characters in a string (excluding spaces).
    """
    return sum(1 for char in text if not char.isspace())


# Pair 13:: String Manipulation
def reverse_string(text: str) -> str:
    """
    Returns the reverse of the given string.
    """
    return text[::-1]

def factorial(n: int) -> int:
    """
    Calculates the factorial of n.
    """
    if n < 0:
        raise ValueError("Negative values are not allowed.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
# Pair 14: Mathematical Sequences


def is_palindrome(text: str) -> bool:
    """
    Checks if the given string is a palindrome.
    """
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def fibonacci_recursive(n: int) -> int:
    """
    Returns the nth Fibonacci number using recursion.
    """
    if n < 0:
        raise ValueError("Negative values are not allowed.")
    if n in (0, 1):
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Pair 15: Prime Number Utilities
def is_prime(n: int) -> bool:
    """
    Checks if n is a prime number.
    """
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def sort_numbers_ascending(numbers: list[float]) -> list[float]:
    """
    Returns a new list with the numbers sorted in ascending order.
    """
    return sorted(numbers)

# Pair 16: Common Divisors and Multiples
def gcd(a: int, b: int) -> int:
    """
    Calculates the greatest common divisor (GCD) of a and b.
    """
    while b:
        a, b = b, a % b
    return a

def next_prime(n: int) -> int:
    """
    Finds the next prime number greater than n.
    """
    candidate = n + 1
    while True:
        if is_prime(candidate):
            return candidate
        candidate += 1



# Pair 17: Number Sorting
def lcm(a: int, b: int) -> int:
    """
    Calculates the least common multiple (LCM) of a and b.
    """
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

def sort_numbers_descending(numbers: list[float]) -> list[float]:
    """
    Returns a new list with the numbers sorted in descending order.
    """
    return sorted(numbers, reverse=True)


# Pair 18: String Cleaning
import string

def remove_whitespace(text: str) -> str:
    """
    Removes all whitespace from the string.
    """
    return "".join(text.split())

def encrypt_caesar_cipher(text: str, shift: int) -> str:
    """
    Encrypts the text using a Caesar cipher with the given shift.
    """
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


# Pair 19: Statistical Measures
import string
def remove_punctuation(text: str) -> str:
    """
    Removes punctuation characters from the string.
    """
    return "".join(char for char in text if char not in string.punctuation)


def calculate_mode(numbers: list[float]) -> list[float]:
    """
    Calculates the mode(s) of a list of numbers.
    Returns a list of numbers that appear most frequently.
    """
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    max_freq = max(frequency.values(), default=0)
    return [num for num, freq in frequency.items() if freq == max_freq]


# Pair 20: Simple Caesar Cipher
def calculate_median(numbers: list[float]) -> float:
    """
    Calculates the median of a list of numbers.
    """
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    if n == 0:
        raise ValueError("Empty list has no median.")
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    else:
        return sorted_nums[mid]

def decrypt_caesar_cipher(text: str, shift: int) -> str:
    """
    Decrypts the text encrypted by a Caesar cipher with the given shift.
    """
    return encrypt_caesar_cipher(text, -shift)

# Pair 21: Dictionary Utilities
def merge_dictionaries(dict_a: dict, dict_b: dict) -> dict:
    """
    Merges two dictionaries into a new one.
    In case of key conflicts, values from dict_b are used.
    """
    merged = dict_a.copy()
    merged.update(dict_b)
    return merged

def find_duplicates(items: list) -> list:
    """
    Returns a list of duplicate elements from the input list.
    Each duplicate is returned once.
    """
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)

# Pair 22: List Analysis
from datetime import datetime
def format_date(date_obj: datetime, fmt: str = "%B %d, %Y") -> str:
    """
    Formats a datetime object into a string based on the given format.
    """
    return date_obj.strftime(fmt)


def count_occurrences(items: list) -> dict:
    """
    Counts the occurrences of each element in the list.
    Returns a dictionary with items as keys and counts as values.
    """
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


# Pair 23: JSON File Operations
import json

def read_json_file(file_path: str) -> dict:
    """
    Reads a JSON file and returns the parsed dictionary.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_json_file(file_path: str, data: dict) -> None:
    """
    Writes the given dictionary to a file in JSON format.
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)


# Pair 24: Date Utilities
from datetime import datetime

def parse_date(date_str: str, fmt: str = "%Y-%m-%d") -> datetime:
    """
    Parses a date string into a datetime object using the given format.
    """
    return datetime.strptime(date_str, fmt)

def x(d: dict) -> dict:
    """
    Inverts a dictionary by swapping keys and values.
    Assumes all values are unique and hashable.
    """
    return {value: key for key, value in d.items()}


# Pair 25: Exponentiation Methods
def power_iterative(base: float, exponent: int) -> float:
    """
    Calculates the power using an iterative approach.
    Only supports non-negative exponents.
    """
    result = 1.0
    for _ in range(exponent):
        result *= base
    return result

def count_uppercase(text: str) -> int:
    """
    Counts the number of uppercase letters in the given text.
    """
    return sum(1 for char in text if char.isupper())

# Pair 26: Random Number Generators
import random

def get_random_integer(lower: int, upper: int) -> int:
    """
    Returns a random integer between lower and upper (inclusive).
    """
    return random.randint(lower, upper)

def power_recursive(base: float, exponent: int) -> float:
    """
    Calculates the power using recursion.
    Only supports non-negative exponents.
    """
    if exponent == 0:
        return 1.0
    return base * power_recursive(base, exponent - 1)


# Pair 27: Bitwise Operations
def count_set_bits(n: int) -> int:
    """
    Counts the number of 1s (set bits) in the binary representation of an integer.
    """
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


def difference_elements(list_a: list, list_b: list) -> list:
    """
    Returns a list of elements that are in list_a but not in list_b.
    """
    return list(set(list_a) - set(list_b))

# Pair 28: String Character Analysis
def count_consonants(text: str) -> int:
    """
    Counts the number of consonant letters in the given text.
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char.isalpha() and char not in vowels)
import random
def get_random_float(lower: float, upper: float) -> float:
    """
    Returns a random float between lower and upper.
    """
    return random.uniform(lower, upper)



# Pair 29: List Set Operations
def common_elements(list_a: list, list_b: list) -> list:
    """
    Returns a list of common elements between two lists.
    """
    return list(set(list_a) & set(list_b))


def is_power_of_two(n: int) -> bool:
    """
    Checks whether an integer is a power of two.
    """
    return n > 0 and (n & (n - 1)) == 0


# Pair 30: Complex Number Operations
def calculate_compound_interest(principal: float, rate: float, time: float, n: int = 1) -> float:
    """
    Calculates compound interest given principal, annual rate (in percentage), time in years,
    and the number of times interest is compounded per year.
    """
    return principal * (1 + (rate / (100 * n)))**(n * time) - principal


def multiply_complex(c1: complex, c2: complex) -> complex:
    """
    Returns the product of two complex numbers.
    """
    return c1 * c2
# Pair 31: Password Utilities
def generate_random_password(length: int) -> str:
    """
    Generates a random password of given length using letters, digits, and punctuation.
    """
    import random, string
    if length <= 0:
        return ""
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def add_complex(c1: complex, c2: complex) -> complex:
    """
    Returns the sum of two complex numbers.
    """
    return c1 + c2

# Pair 32: Interest Calculations
def calculate_simple_interest(principal: float, rate: float, time: float) -> float:
    """
    Calculates simple interest given principal, annual rate (in percentage), and time in years.
    """
    return (principal * rate * time) / 100

def validate_password_complexity(password: str) -> bool:
    """
    Validates if a password contains at least one lowercase, uppercase, digit, and punctuation.
    """
    import string
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_punct = any(c in string.punctuation for c in password)
    return has_lower and has_upper and has_digit and has_punct



# Pair 33: String Manipulation
def reverse_word_order(text: str) -> str:
    """
    Reverses the order of words in the provided string.
    """
    return ' '.join(text.split()[::-1])
import string
def sort_dict_by_value_ascending(d: dict) -> list:
    """
    Returns a list of (key, value) tuples sorted by value in ascending order.
    """
    return sorted(d.items(), key=lambda item: item[1])

# Pair 34: Dictionary Sorting


def sort_dict_by_value_descending(d: dict) -> list:
    """
    Returns a list of (key, value) tuples sorted by value in descending order.
    """
    return sorted(d.items(), key=lambda item: item[1], reverse=True)

def get_file_extension(file_path: str) -> str:
    """
    Extracts and returns the file extension from a given file path.
    """
    import os
    return os.path.splitext(file_path)[1]


# Pair 35: File Path Utilities

def get_file_name(file_path: str) -> str:
    """
    Extracts and returns the file name (with extension) from a given file path.
    """
    import os
    return os.path.basename(file_path)

def are_anagrams(str1: str, str2: str) -> bool:
    """
    Checks if two strings are anagrams of each other (ignoring spaces and case).
    """
    normalize = lambda s: sorted(s.replace(" ", "").lower())
    return normalize(str1) == normalize(str2)


# Pair 36: String Case Conversions
def product_of_digits(n: int) -> int:
    """
    Returns the product of the digits of the given integer.
    """
    product = 1
    for digit in str(abs(n)):
        product *= int(digit)
    return product


def to_snake_case(text: str) -> str:
    """
    Converts a string with spaces or camelCase to snake_case.
    """
    import re
    text = re.sub('([A-Z])', r' \1', text).replace('-', ' ')
    words = text.split()
    return '_'.join(word.lower() for word in words)


# Pair 37: Digit Operations
def sum_of_digits(n: int) -> int:
    """
    Returns the sum of the digits of the given integer.
    """
    return sum(int(digit) for digit in str(abs(n)))

def merge_sorted_lists(list_a: list[int], list_b: list[int]) -> list[int]:
    """
    Merges two sorted lists into one sorted list.
    """
    merged = []
    i = j = 0
    while i < len(list_a) and j < len(list_b):
        if list_a[i] <= list_b[j]:
            merged.append(list_a[i])
            i += 1
        else:
            merged.append(list_b[j])
            j += 1
    merged.extend(list_a[i:])
    merged.extend(list_b[j:])
    return merged

# Pair 38: Sorted List Operations
def to_camel_case(text: str) -> str:
    """
    Converts a string with spaces or underscores to camelCase.
    """
    words = text.replace('_', ' ').split()
    if not words:
        return ""
    return words[0].lower() + ''.join(word.capitalize() for word in words[1:])

def intersect_sorted_lists(list_a: list[int], list_b: list[int]) -> list[int]:
    """
    Returns a list containing the intersection of two sorted lists.
    """
    intersection = []
    i = j = 0
    while i < len(list_a) and j < len(list_b):
        if list_a[i] == list_b[j]:
            intersection.append(list_a[i])
            i += 1
            j += 1
        elif list_a[i] < list_b[j]:
            i += 1
        else:
            j += 1
    return intersection


# Pair 39: Number Filtering
def stringify_values(d: dict) -> dict:
    """
    Returns a new dictionary with all values converted to strings.
    """
    return {key: str(value) for key, value in d.items()}

def filter_perfect_squares(numbers: list[int]) -> list[int]:
    """
    Filters and returns only the perfect square numbers from the given list.
    """
    def is_perfect_square(n: int) -> bool:
        if n < 0:
            return False
        root = int(n**0.5)
        return root * root == n
    return [n for n in numbers if is_perfect_square(n)]


# Pair 40: Parentheses Analysis
def are_parentheses_balanced(expression: str) -> bool:
    """
    Checks if the parentheses in the expression are balanced.
    """
    stack = []
    for char in expression:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return not stack

def filter_primes(numbers: list[int]) -> list[int]:
    """
    Filters and returns only the prime numbers from the given list.
    """
    def is_prime(n: int) -> bool:
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    return [n for n in numbers if is_prime(n)]

# Pair 41: Word Length Analysis
def find_longest_word(sentence: str) -> str:
    """
    Returns the longest word in a sentence.
    If multiple words are the longest, returns the first occurrence.
    """
    words = sentence.split()
    return max(words, key=len) if words else ""

def find_shortest_word(sentence: str) -> str:
    """
    Returns the shortest word in a sentence.
    If multiple words are the shortest, returns the first occurrence.
    """
    words = sentence.split()
    return min(words, key=len) if words else ""


# Pair 42: List Combination
def merge_lists_unique(list_a: list, list_b: list) -> list:
    """
    Merges two lists and returns a list of unique elements.
    The order of first appearance is preserved.
    """
    seen = set()
    result = []
    for item in list_a + list_b:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

def calculate_std_deviation(numbers: list[float]) -> float:
    """
    Calculates the standard deviation of a list of numbers.
    """
    from math import sqrt
    return sqrt(calculate_variance(numbers))



# Pair 43: Dictionary Key/Value Transformations
def uppercase_keys(d: dict) -> dict:
    """
    Returns a new dictionary with all keys converted to uppercase.
    """
    return {str(key).upper(): value for key, value in d.items()}

def max_parentheses_depth(expression: str) -> int:
    """
    Returns the maximum nesting depth of parentheses in the expression.
    """
    max_depth = depth = 0
    for char in expression:
        if char == '(':
            depth += 1
            max_depth = max(max_depth, depth)
        elif char == ')':
            if depth > 0:
                depth -= 1
    return max_depth


# Pair 44: Statistical Measures
def calculate_variance(numbers: list[float]) -> float:
    """
    Calculates the variance of a list of numbers.
    """
    if not numbers:
        raise ValueError("List is empty")
    mean = sum(numbers) / len(numbers)
    return sum((x - mean) ** 2 for x in numbers) / len(numbers)

def is_sorted(lst: list) -> bool:
    """
    Checks if a list is sorted in non-decreasing order.
    """
    return all(lst[i] <= lst[i + 1] for i in range(len(lst) - 1))

# Pair 45: List Order Checks

def union_sorted_lists(list_a: list[int], list_b: list[int]) -> list[int]:
    """
    Returns the union of two sorted lists as a sorted list without duplicates.
    """
    return sorted(set(list_a) | set(list_b))



def is_strictly_increasing(lst: list) -> bool:
    """
    Checks if a list is strictly increasing.
    """
    return all(lst[i] < lst[i + 1] for i in range(len(lst) - 1))


# Pair 46: List Flattening


def deep_flatten(nested_list: list) -> list:
    """
    Recursively flattens a nested list of arbitrary depth.
    """
    flat = []
    for item in nested_list:
        if isinstance(item, list):
            flat.extend(deep_flatten(item))
        else:
            flat.append(item)
    return flat
def generate_random_hex(length: int) -> str:
    """
    Generates a random hexadecimal string of the specified length.
    """
    import random, string
    hex_chars = string.hexdigits.lower()
    return ''.join(random.choice(hex_chars) for _ in range(length))

# Pair 47: Random String Generators

def measure_execution_time(func, *args, **kwargs) -> float:
    """
    Measures and returns the execution time of a function in seconds.
    """
    import time
    start_time = time.time()
    func(*args, **kwargs)
    return time.time() - start_time

def generate_random_binary(length: int) -> str:
    """
    Generates a random binary string of the specified length.
    """
    import random
    return ''.join(random.choice('01') for _ in range(length))


# Pair 48: Execution Timing Utilities

def flatten_list(nested_list: list) -> list:
    """
    Flattens a one-level nested list.
    """
    return [item for sublist in nested_list for item in sublist]

def execution_time_logger(func):
    """
    A decorator that logs the execution time of the decorated function.
    """
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start_time
        print(f"{func.__name__} executed in {elapsed:.6f} seconds")
        return result
    return wrapper


# Pair 49: List Conversion Utilities
def numbers_to_strings(numbers: list[float]) -> list[str]:
    """
    Converts a list of numbers to a list of their string representations.
    """
    return [str(num) for num in numbers]

def validate_email(email: str) -> bool:
    """
    Validates an email address using a simple regex.
    """
    import re
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

# Pair 50: Email Utilities

def strings_to_ints(strings: list[str]) -> list[int]:
    """
    Converts a list of strings to integers, ignoring strings that cannot be converted.
    """
    result = []
    for s in strings:
        try:
            result.append(int(s))
        except ValueError:
            continue
    return result

def extract_email_domain(email: str) -> str:
    """
    Extracts and returns the domain part of an email address.
    """
    if "@" not in email:
        return ""
    return email.split("@")[-1]
