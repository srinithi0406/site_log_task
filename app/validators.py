import re

def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)


def is_valid_version(version):
    # Accepts formats like 6.4 or 6.5.1
    pattern = r"^\d+\.\d+(\.\d+)?$"
    return re.match(pattern, version)