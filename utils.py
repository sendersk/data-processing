import re
import pycountry


# Validate first name
def is_valid_firstname(firstname: str) -> bool:
    """
    Validates that the first name:
    - is a string
    - has at least 2 characters
    - contains only alphabetic characters
    """
    if not isinstance(firstname, str) or len(firstname.strip()) < 2:
        return False
    return firstname.isalpha()

# Validate last name
def is_valid_lastname(lastname: str) -> bool:
    """
    Validates that the last name:
    - is a string
    - has at least 2 characters
    - contains only alphabetic characters
    """
    if not isinstance(lastname, str) or len(lastname.strip()) < 2:
        return False
    return lastname.isalpha()


# Validate email
def is_valid_email(email: str) -> bool:
    """
    Validates that the email:
    - is a string
    - matches a basic email regex pattern
    """
    if not isinstance(email, str):
        return False
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None


# Validate country code
VALID_COUNTRY_CODES = {country.alpha_2 for country in pycountry.countries}

def is_valid_country_code(code: str) -> bool:
    """
    Validates that the country code:
    - is a string
    - is part of a predefined list of valid ISO codes
    """
    if not isinstance(code, str):
        return False
    return code.upper() in VALID_COUNTRY_CODES