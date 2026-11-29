
def reduce_to_single_digit(number):
    while number > 9:
        number = sum(int(digit) for digit in str(number))
    return number


def calculate_mulank(day):
    if not isinstance(day, int) or not 1 <= day <= 31:
        raise ValueError("Day must be between 1 and 31")

    return reduce_to_single_digit(day)


def calculate_bhagyank(day, month, year):
    from datetime import date

    date(day, month, year)

    dob = f"{day:02d}{month:02d}{year:04d}"
    total = sum(int(digit) for digit in dob)

    return reduce_to_single_digit(total)


def calculate_name_number(name):
    letter_values = {
        "A": 1, "I": 1, "J": 1, "Q": 1, "Y": 1,
        "B": 2, "K": 2, "R": 2,
        "C": 3, "G": 3, "L": 3, "S": 3,
        "D": 4, "M": 4, "T": 4,
        "E": 5, "H": 5, "N": 5, "X": 5,
        "U": 6, "V": 6, "W": 6,
        "O": 7, "Z": 7,
        "F": 8, "P": 8
    }

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Please enter a valid name")

    total = sum(
        letter_values.get(letter, 0)
        for letter in name.upper()
        if letter.isalpha()
    )

    if total == 0:
        raise ValueError("No valid letters found")

    return reduce_to_single_digit(total)

