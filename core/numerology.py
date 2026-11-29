 """
ASTROVEDA – Numerology Engine
Source basis: user-provided Mulank 1–9 and Life Path change-handling reference images.

No third-party packages required.
This module calculates Mulank, Bhagyank/Life Path and Pythagorean name number,
and creates a detailed Hindi consultation report.
"""

from datetime import date
import re

# ---------------------------------------------------------------------
# CORE CALCULATIONS
# ---------------------------------------------------------------------

PYTHAGOREAN_MAP = {
    **dict.fromkeys("AJS", 1), **dict.fromkeys("BKT", 2),
    **dict.fromkeys("CLU", 3), **dict.fromkeys("DMV", 4),
    **dict.fromkeys("ENW", 5), **dict.fromkeys("FOX", 6),
    **dict.fromkeys("GPY", 7), **dict.fromkeys("HQZ", 8),
    **dict.fromkeys("IR", 9),
}

MASTER_NUMBERS = (11, 22, 33)


def digit_sum(number):
    """Reduce a positive integer to one digit."""
    number = abs(int(number))
    while number > 9:
        number = sum(int(digit) for digit in str(number))
    return number


def reduce_number(number, preserve_master=True):
    """Reduce a number, optionally retaining 11, 22 and 33."""
    number = abs(int(number))
    if preserve_master and number in MASTER_NUMBERS:
        return number
    while number > 9:
        number = sum(int(digit) for digit in str(number))
        if preserve_master and number in MASTER_NUMBERS:
            return number
    return number


def calculate_mulank(birth_date):
    """
    Mulank is calculated from the day of birth only.
    Accepts date object or a string in DD-MM-YYYY / DD-MM-YY format.
    """
    if isinstance(birth_date, str):
        cleaned = birth_date.strip().replace("/", "-").replace(".", "-")
        day = int(cleaned.split("-")[0])
    elif isinstance(birth_date, date):
        day = birth_date.day
    else:
        day = int(birth_date)

    if not 1 <= day <= 31:
        raise ValueError("जन्म तारीख 1 से 31 के बीच होनी चाहिए।")
    return digit_sum(day)


def calculate_bhagyank(birth_date):
    """
    Bhagyank / Life Path: add every digit of DDMMYYYY.
    Master totals 11, 22 and 33 are retained.
    """
    if isinstance(birth_date, str):
        digits = re.sub(r"\D", "", birth_date)
        if len(digits) != 8:
            raise ValueError("कृपया जन्मतिथि DD-MM-YYYY format में दें।")
    elif isinstance(birth_date, date):
        digits = birth_date.strftime("%d%m%Y")
    else:
        raise TypeError("जन्मतिथि date object या DD-MM-YYYY string होनी चाहिए।")

    total = sum(int(x) for x in digits)
    return reduce_number(total, preserve_master=True)


def calculate_name_number(full_name):
    """Pythagorean name number for English/Roman-letter spelling."""
    total = 0
    for char in str(full_name).upper():
        total += PYTHAGOREAN_MAP.get(char, 0)
    return reduce_number(total, preserve_master=True)


# ---------------------------------------------------------------------
# MULANK PROFILES – COMPILED FROM THE PROVIDED REFERENCE IMAGES
# ---------------------------------------------------------------------

MULANK_PROFILES = {