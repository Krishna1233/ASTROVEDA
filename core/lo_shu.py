from collections import Counter
from datetime import date, datetime




# ============================================================
# ASTROVEDA - LO SHU GRID ANALYSIS ENGINE
# File: core/lo_shu.py
# ============================================================

from datetime import date


# ------------------------------------------------------------
# 1. LO SHU GRID
# ------------------------------------------------------------

LO_SHU_LAYOUT = [
    [4, 9, 2],
    [3, 5, 7],
    [8, 1, 6]
]


# ------------------------------------------------------------
# 2. NUMBER PLANETS
# ------------------------------------------------------------

NUMBER_PLANETS = {
    1: "Sun - सूर्य",
    2: "Moon - चंद्र",
    3: "Jupiter - बृहस्पति",
    4: "Rahu - राहु",
    5: "Mercury - बुध",
    6: "Venus - शुक्र",
    7: "Ketu - केतु",
    8: "Saturn - शनि",
    9: "Mars - मंगल"
}


# ------------------------------------------------------------
# 3. NUMBER CHARACTERISTICS
# ------------------------------------------------------------

NUMBER_CHARACTERISTICS = {
    1: "नेतृत्व, आत्मविश्वास और स्वतंत्रता",
    2: "सहयोग, संवेदनशीलता और भावनात्मक समझ",
    3: "ज्ञान, रचनात्मकता और अभिव्यक्ति",
    4: "अनुशासन, व्यवस्था और व्यावहारिक सोच",
    5: "बुद्धिमत्ता, संवाद और संतुलन",
    6: "प्रेम, जिम्मेदारी और सामंजस्य",
    7: "आत्मचिंतन, शोध और आध्यात्मिकता",
    8: "धैर्य, कर्म और प्रबंधन",
    9: "साहस, ऊर्जा और मानवता"
}


# ------------------------------------------------------------
# 4. MISSING NUMBER GUIDANCE
# ------------------------------------------------------------

MISSING_NUMBER_GUIDANCE = {
    1: "आत्मविश्वास और निर्णय लेने की क्षमता विकसित करें।",
    2: "धैर्य, सहयोग और भावनात्मक संतुलन पर ध्यान दें।",
    3: "रचनात्मकता और विचार व्यक्त करने का अभ्यास करें।",
    4: "नियमित दिनचर्या और अनुशासन अपनाएँ।",
    5: "संचार और परिस्थितियों के अनुसार ढलने की क्षमता बढ़ाएँ।",
    6: "परिवार और जिम्मेदारियों में संतुलन बनाएँ।",
    7: "अध्ययन, आत्मचिंतन और अनुभव से सीखें।",
    8: "वित्तीय अनुशासन और दीर्घकालीन योजना बनाएँ।",
    9: "साहस, करुणा और सामाजिक योगदान को बढ़ावा दें।"
}


# ------------------------------------------------------------
# 5. SIX PLANES
# ------------------------------------------------------------

SIX_PLANES = {
    "Mental Plane": {
        "numbers": [4, 9, 2],
        "name": "मानसिक स्तर",
        "description": "सोच, विश्लेषण, योजना और मानसिक दृष्टिकोण।"
    },
    "Emotional Plane": {
        "numbers": [3, 5, 7],
        "name": "भावनात्मक स्तर",
        "description": "भावनाएँ, संवेदनशीलता और आंतरिक अभिव्यक्ति।"
    },
    "Practical Plane": {
        "numbers": [8, 1, 6],
        "name": "व्यावहारिक स्तर",
        "description": "कार्यशैली, अनुशासन और वास्तविक जीवन में क्रियान्वयन।"
    },
    "Thought Plane": {
        "numbers": [4, 3, 8],
        "name": "विचार स्तर",
        "description": "विचारों को समझने और व्यवस्थित करने की प्रवृत्ति।"
    },
    "Will Plane": {
        "numbers": [9, 5, 1],
        "name": "इच्छाशक्ति स्तर",
        "description": "संकल्प, आत्मबल और लक्ष्य के प्रति प्रतिबद्धता।"
    },
    "Action Plane": {
        "numbers": [2, 7, 6],
        "name": "क्रियात्मक स्तर",
        "description": "व्यवहार, कार्य और विचारों को लागू करने की क्षमता।"
    }
}


# ------------------------------------------------------------
# 6. DATE DIGITS
# ------------------------------------------------------------

def get_date_digits(day, month, year):
    birth_date = date(int(year), int(month), int(day))
    return [
        int(digit)
        for digit in birth_date.strftime("%d%m%Y")
        if digit != "0"
    ]


# ------------------------------------------------------------
# 7. NUMBER COUNTS
# ------------------------------------------------------------

def get_number_counts(day, month, year):
    digits = get_date_digits(day, month, year)

    counts = {
        number: digits.count(number)
        for number in range(1, 10)
    }

    present = {
        number: count
        for number, count in counts.items()
        if count > 0
    }

    missing = [
        number
        for number, count in counts.items()
        if count == 0
    ]

    repeated = {
        number: count
        for number, count in counts.items()
        if count > 1
    }

    return {
        "counts": counts,
        "present_numbers": present,
        "missing_numbers": missing,
        "repeated_numbers": repeated
    }


# ------------------------------------------------------------
# 8. GRID DISPLAY
# ------------------------------------------------------------

def generate_grid_display(day, month, year):
    result = get_number_counts(day, month, year)
    counts = result["counts"]

    grid = []

    for row in LO_SHU_LAYOUT:
        grid_row = []

        for number in row:
            grid_row.append({
                "number": number,
                "count": counts[number],
                "present": counts[number] > 0,
                "missing": counts[number] == 0,
                "repeated": counts[number] > 1,
                "planet": NUMBER_PLANETS[number]
            })

        grid.append(grid_row)

    return grid


# ------------------------------------------------------------
# 9. SIX PLANES ANALYSIS
# ------------------------------------------------------------

def analyze_six_planes(counts):
    result = {}

    for key, plane in SIX_PLANES.items():
        numbers = plane["numbers"]

        total = sum(counts[number] for number in numbers)
        present = [
            number for number in numbers
            if counts[number] > 0
        ]
        missing = [
            number for number in numbers
            if counts[number] == 0
        ]

        result[key] = {
            "name": plane["name"],
            "numbers": numbers,
            "total_count": total,
            "present_numbers": present,
            "missing_numbers": missing,
            "description": plane["description"]
        }

    return result


# ------------------------------------------------------------
# 10. NUMBER DETAILS
# ------------------------------------------------------------

def get_number_details(number):
    return {
        "number": number,
        "planet": NUMBER_PLANETS[number],
        "characteristics": NUMBER_CHARACTERISTICS[number],
        "guidance": MISSING_NUMBER_GUIDANCE[number]
    }


# ------------------------------------------------------------
# 11. MISSING NUMBER REPORT
# ------------------------------------------------------------

def generate_missing_number_report(missing_numbers):
    report = []

    for number in missing_numbers:
        report.append(get_number_details(number))

    return report


# ------------------------------------------------------------
# 12. COMPLETE GRID ANALYSIS
# ------------------------------------------------------------

def analyze_lo_shu_grid(day, month, year):
    result = get_number_counts(day, month, year)
    counts = result["counts"]

    return {
        "grid": LO_SHU_LAYOUT,
        "grid_display": generate_grid_display(
            day, month, year
        ),
        "counts": counts,
        "present_numbers": result["present_numbers"],
        "missing_numbers": result["missing_numbers"],
        "repeated_numbers": result["repeated_numbers"],
        "number_details": {
            number: get_number_details(number)
            for number in range(1, 10)
        },
        "missing_number_report": generate_missing_number_report(
            result["missing_numbers"]
        ),
        "six_planes": analyze_six_planes(counts)
    }


# ------------------------------------------------------------
# 13. LO SHU SUMMARY
# ------------------------------------------------------------

def get_lo_shu_summary(day, month, year):
    result = analyze_lo_shu_grid(day, month, year)

    return {
        "present_count": len(result["present_numbers"]),
        "missing_count": len(result["missing_numbers"]),
        "repeated_count": len(result["repeated_numbers"]),
        "present_numbers": result["present_numbers"],
        "missing_numbers": result["missing_numbers"],
        "repeated_numbers": result["repeated_numbers"]
    }


# ------------------------------------------------------------
# 14. COMPLETE LO SHU REPORT
# ------------------------------------------------------------

def generate_lo_shu_report(day, month, year, name=None):
    result = analyze_lo_shu_grid(day, month, year)

    report = []

    report.append("ASTROVEDA - LO SHU GRID REPORT")
    report.append("=" * 40)

    if name:
        report.append(f"Name: {name}")

    report.append(
        f"Birth Date: {int(day):02d}-{int(month):02d}-{int(year)}"
    )

    report.append("\nPRESENT NUMBERS")

    for number, count in result["present_numbers"].items():
        report.append(
            f"{number} - {NUMBER_PLANETS[number]} "
            f"| Count: {count}"
        )

    report.append("\nMISSING NUMBERS")

    for number in result["missing_numbers"]:
        report.append(
            f"{number} - {NUMBER_PLANETS[number]} "
            f"| {MISSING_NUMBER_GUIDANCE[number]}"
        )

    report.append("\nREPEATED NUMBERS")

    if result["repeated_numbers"]:
        for number, count in result["repeated_numbers"].items():
            report.append(f"{number} appears {count} times")
    else:
        report.append("No repeated numbers")

    report.append("\nSIX PLANES ANALYSIS")

    for plane in result["six_planes"].values():
        report.append(
            f"\n{plane['name']}: {plane['description']}"
        )
        report.append(
            f"Present: {plane['present_numbers']}"
        )
        report.append(
            f"Missing: {plane['missing_numbers']}"
        )

    report.append("\nNote: Numerology is a traditional belief system.")

    return "\n".join(report)


# ------------------------------------------------------------
# 15. QUICK SUMMARY
# ------------------------------------------------------------

def get_lo_shu_quick_summary(day, month, year):
    result = analyze_lo_shu_grid(day, month, year)

    return (
        f"Present Numbers: {list(result['present_numbers'].keys())}\n"
        f"Missing Numbers: {result['missing_numbers']}\n"
        f"Repeated Numbers: {result['repeated_numbers']}"
    )
 ============================================================
# 16. REPEATED NUMBER ANALYSIS
# ============================================================

REPEATED_NUMBER_GUIDANCE = {
    1: "आत्मविश्वास और नेतृत्व की प्रवृत्ति पर ध्यान दें। अहंकार से बचें।",
    2: "संवेदनशीलता और सहयोग की प्रवृत्ति को संतुलित रखें।",
    3: "रचनात्मकता और अभिव्यक्ति को सकारात्मक दिशा दें।",
    4: "व्यवस्था और अनुशासन के साथ लचीलापन भी रखें।",
    5: "विचारों और संवाद में संतुलन बनाए रखें।",
    6: "परिवार और जिम्मेदारियों के बीच संतुलन रखें।",
    7: "आत्मचिंतन के साथ व्यावहारिक जीवन से जुड़े रहें।",
    8: "महत्वाकांक्षा के साथ धैर्य और जिम्मेदारी बनाए रखें।",
    9: "ऊर्जा और साहस को रचनात्मक कार्यों में लगाएँ।"
}


def analyze_repeated_numbers(repeated_numbers):
    result = []

    for number, count in repeated_numbers.items():
        result.append({
            "number": number,
            "count": count,
            "planet": NUMBER_PLANETS[number],
            "characteristics": NUMBER_CHARACTERISTICS[number],
            "interpretation": REPEATED_NUMBER_GUIDANCE[number]
        })

    return result


# ============================================================
# 17. PLANE STRENGTH ANALYSIS
# ============================================================

def analyze_plane_strength(six_planes):
    result = {}

    for key, plane in six_planes.items():
        total = plane["total_count"]

        if total == 0:
            strength = "No digits present"
        elif total == 1:
            strength = "Limited representation"
        elif total <= 3:
            strength = "Moderate representation"
        else:
            strength = "High representation"

        result[key] = {
            "name": plane["name"],
            "count": total,
            "strength": strength,
            "description": plane["description"]
        }

    return result


# ============================================================
# 18. DIAGONAL ANALYSIS
# ============================================================

def analyze_diagonals(counts):
    diagonals = {
        "1-5-9": [1, 5, 9],
        "3-5-7": [3, 5, 7]
    }

    result = {}

    for name, numbers in diagonals.items():
        present = [
            number for number in numbers
            if counts[number] > 0
        ]

        missing = [
            number for number in numbers
            if counts[number] == 0
        ]

        result[name] = {
            "numbers": numbers,
            "present": present,
            "missing": missing,
            "count": sum(counts[number] for number in numbers)
        }

    return result


# ============================================================
# 19. GRID BALANCE
# ============================================================

def analyze_grid_balance(counts):
    total = sum(counts.values())
    present = sum(1 for count in counts.values() if count > 0)
    missing = 9 - present

    return {
        "total_digits": total,
        "present_digit_types": present,
        "missing_digit_types": missing,
        "repeated_digit_types": sum(
            1 for count in counts.values() if count > 1
        ),
        "grid_coverage": round((present / 9) * 100, 2)
    }


# ============================================================
# 20. COMPLETE ADVANCED LO SHU ANALYSIS
# ============================================================

def generate_advanced_lo_shu_analysis(day, month, year):
    analysis = analyze_lo_shu_grid(day, month, year)

    counts = analysis["counts"]

    return {
        **analysis,
        "repeated_analysis": analyze_repeated_numbers(
            analysis["repeated_numbers"]
        ),
        "plane_strength": analyze_plane_strength(
            analysis["six_planes"]
        ),
        "diagonal_analysis": analyze_diagonals(counts),
        "grid_balance": analyze_grid_balance(counts)
    }


