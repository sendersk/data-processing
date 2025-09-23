import re
import pycountry
import unicodedata

# Validate first name
def is_valid_firstname(firstname: str) -> bool:
    """
    Validate a first name.

    Rules:
    - firstname must be a string and at least 2 non-space characters long
    - allows multiple parts separated by spaces or hyphens
    - allows internal apostrophes (') and typographic apostrophe (’)
    - after removing apostrophes, each part must consist only of alphabetic characters
    - returns False for None, Nan, numbers, or strings containing digits/symbols (except - and ')
    """
    # Basic type check
    if not isinstance(firstname, str):
        return False

    # Normalize unicode and trim
    name = unicodedata.normalize("NFKC", firstname).strip()
    if len(name) < 2:
        return False

    # Split into parts on whitespace or hyphen (one or more)
    parts = re.split(r"[\s\-]+", name)
    if not parts:
        return False

    for part in parts:
        # Allow ASCII apostrophe ' and typographic apostrophe ’
        cleaned = part.replace("'", "").replace("’", "")
        if cleaned == "" or not cleaned.isalpha():
            return False

    return True


# Validate last name
def is_valid_lastname(lastname: str) -> bool:
    """
    Validate a last name.

    Rules:
    - lastname must be a string and at least 2 non-space characters long
    - allows multiple parts separated by spaces or hyphens
    - allows internal apostrophes (') and typographic apostrophe (’)
    - after removing apostrophes, each part must consist only of alphabetic characters
    - returns False for None, Nan, numbers, or strings containing digits/symbols (except - and ')
    """
    # Basic type check (handles None, float('nan'), etc.)
    if not isinstance(lastname, str):
        return False

    # Normalize unicode and trim
    name = unicodedata.normalize("NFKC", lastname).strip()
    if len(name) < 2:
        return False

    # Split into parts on whitespace or hyphen (one or more)
    parts = re.split(r"[\s\-]+", name)
    if not parts:
        return False

    for part in parts:
        # Allow ASCII apostrophe ' and typographic apostrophe ’
        cleaned = part.replace("'", "").replace("’", "")
        # Each cleaned part must be non-empty and contain only letters
        if cleaned == "" or not cleaned.isalpha():
            return False

    return True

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