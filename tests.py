import math
from utils import (
    is_valid_firstname,
    is_valid_lastname,
    is_valid_email,
    is_valid_country_code
)

# Firstname tests
print(is_valid_firstname("Anna"))     # ✅ True
print(is_valid_firstname("A"))        # ❌ False
print(is_valid_firstname("An3a"))     # ❌ False

# Lastname tests
print(is_valid_lastname("Kowalski"))  # ✅ True
print(is_valid_lastname("K"))         # ❌ False

# Email tests
print(is_valid_email("anna@example.com"))   # ✅ True
print(is_valid_email("annaexample.com"))    # ❌ False
print(is_valid_email("anna@com"))           # ❌ False

# Country code tests
print(is_valid_country_code("PL"))   # ✅ True
print(is_valid_country_code("XYZ"))  # ❌ False
print(is_valid_country_code("us"))   # ✅ True (converted to uppercase)

# More Lastname tests
cases = [
    ("Van Daalen", True),
    ("O'Neill", True),
    ("Smith-Jones", True),
    ("Jean-Claude Van Damme", True),
    ("K", False),
    ("An3", False),
    (None, False),
    (float("nan"), False),
    ("St. John", False),   # contains a dot -> treated as invalid in this rule set
    ("De la Cruz", True),
    ("D'Angelo", True),
]

for val, expected in cases:
    result = is_valid_lastname(val)
    print(f"{val!r:25} -> {result} (expected {expected})")

# More Firstname tests
cases = [
    ("Anna", True),
    ("Jean-Claude", True),
    ("Mary Ann", True),
    ("O'Connor", True),
    ("J", False),
    ("123", False),
    (None, False),
    ("An3a", False),
]

for val, expected in cases:
    result = is_valid_firstname(val)
    print(f"{val!r:20} -> {result} (expected {expected})")