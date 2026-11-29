
from datetime import date


def validate_birth_date(day, month, year):
    try:
        date(int(year), int(month), int(day))
        return True
    except (ValueError, TypeError):
        return False


def validate_name(name):
    if not isinstance(name, str):
        return False

    cleaned_name = name.strip()

    if len(cleaned_name) < 2:
        return False

    if not any(char.isalpha() for char in cleaned_name):
        return False

    return True


def validate_numerology_input(day, month, year, name):
    return {
        "birth_date_valid": validate_birth_date(
            day, month, year
        ),
        "name_valid": validate_name(name)
    }
