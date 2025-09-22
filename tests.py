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
