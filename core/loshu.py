
from datetime import date


def analyze_loshu(day, month, year):
    # Validate date
    date(day, month, year)

    # Convert date into digits
    dob = f"{day:02d}{month:02d}{year:04d}"

    numbers = [
        int digit for digit in dob
        if digit != "0"
    ]

    # Count each number
    counts = {}

    for number in range(1, 10):
        counts[number] = numbers.count(number)

    # Lo Shu Grid layout
    positions = [
        [4, 9, 2],
        [3, 5, 7],
        [8, 1, 6]
    ]

    grid = []

    for row in positions:
        grid_row = []

        for number in row:
            count = counts[number]

            if count == 0:
                cell = "-"
            else:
                cell = str(number) * count

            grid_row.append(cell)

        grid.append(grid_row)

    missing_numbers = [
        number for number, count in counts.items()
        if count == 0
    ]

    repeated_numbers = {
        number: count
        for number, count in counts.items()
        if count > 1
    }

    return {
        "grid": grid,
        "counts": counts,
        "missing_numbers": missing_numbers,
        "repeated_numbers": repeated_numbers
    }

