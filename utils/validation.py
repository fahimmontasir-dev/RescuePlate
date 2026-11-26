
import re


def validate_malaysian_phone(phone):

    # Remove spaces and hyphens.
    phone = phone.replace(" ", "").replace("-", "")

    # Check Malaysian mobile number format.
    pattern = r"^(?:\+?60|0)1[0-9]{7,9}$"

    return re.fullmatch(pattern, phone) is not None
