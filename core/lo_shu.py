
from collections import Counter
from datetime import date, datetime


# ==========================================
# ASTROVEDA - LO SHU GRID NUMEROLOGY ENGINE
# ==========================================

LO_SHU_LAYOUT = [
    [4, 9, 2],
    [3, 5, 7],
    [8, 1, 6]
]


NUMBER_QUALITIES = {
    1: {
        "name": "आत्मविश्वास और नेतृत्व",
        "planet": "सूर्य",
        "strength": "स्वतंत्र सोच, नेतृत्व क्षमता, आत्मविश्वास और निर्णय लेने की योग्यता।",
        "challenge": "कभी-कभी अहंकार, अधीरता या अपनी बात पर अड़े रहने की प्रवृत्ति।",
        "remedy": "सूर्य को प्रातः जल अर्पित करें, पिता एवं वरिष्ठों का सम्मान करें और नियमित अनुशासन बनाए रखें।"
    },
    2: {
        "name": "भावनात्मक संतुलन और सहयोग",
        "planet": "चंद्रमा",
        "strength": "संवेदनशीलता, कल्पनाशक्ति, सहयोग, समझदारी और संबंधों को निभाने की क्षमता।",
        "challenge": "भावुकता, निर्णय में असमंजस और दूसरों की बातों से जल्दी प्रभावित होना।",
        "remedy": "माता का सम्मान करें, ध्यान का अभ्यास करें और अपने विचारों को स्पष्ट रूप से व्यक्त करने का प्रयास करें।"
    },
    3: {
        "name": "ज्ञान और अभिव्यक्ति",
        "planet": "बृहस्पति",
        "strength": "ज्ञान, रचनात्मकता, संवाद कौशल, शिक्षा और मार्गदर्शन की क्षमता।",
        "challenge": "कभी-कभी अधिक अपेक्षाएँ, अधूरे कार्य या विचारों को व्यवहार में लाने में देरी।",
        "remedy": "गुरुजनों का सम्मान करें, अध्ययन जारी रखें और गुरुवार को जरूरतमंद विद्यार्थियों की सहायता करें।"
    },
    4: {
        "name": "व्यवस्था और व्यावहारिकता",
        "planet": "राहु",
        "strength": "योजना बनाना, मेहनत, संगठन क्षमता, व्यावहारिक सोच और नए तरीके अपनाना।",
        "challenge": "अचानक बदलाव, कठोरता या योजनाओं में अनियमितता की स्थिति।",
        "remedy": "कार्य में नियमितता रखें, जरूरतमंदों की सहायता करें और महत्वपूर्ण निर्णय धैर्यपूर्वक लें।"
    },
    5: {
        "name": "बुद्धि और संतुलन",
        "planet": "बुध",
        "strength": "तर्कशक्ति, संवाद, अनुकूलन क्षमता, व्यापारिक समझ और संतुलन।",
        "challenge": "अस्थिरता, जल्दबाजी या एक साथ कई कार्य शुरू करने की प्रवृत्ति।",
        "remedy": "बुधवार को हरी मूंग का दान करें, वाणी में मधुरता रखें और कार्यों को क्रमबद्ध करें।"
    },
    6: {
        "name": "प्रेम और जिम्मेदारी",
        "planet": "शुक्र",
        "strength": "सौंदर्यबोध, प्रेम, पारिवारिक जिम्मेदारी, सामंजस्य और रचनात्मकता।",
        "challenge": "दूसरों के लिए अत्यधिक त्याग, भावनात्मक अपेक्षाएँ या आरामप्रियता।",
        "remedy": "परिवार के साथ संतुलन बनाए रखें, शुक्रवार को जरूरतमंदों की सहायता करें और कला-सौंदर्य से जुड़ी सकारात्मक गतिविधियाँ अपनाएँ।"
    },
    7: {
        "name": "अंतर्ज्ञान और आत्मचिंतन",
        "planet": "केतु",
        "strength": "गहन विचार, विश्लेषण, आध्यात्मिक रुचि, शोध और अंतर्ज्ञान।",
        "challenge": "अधिक एकांत, संदेह या विचारों में अत्यधिक उलझने की प्रवृत्ति।",
        "remedy": "ध्यान और योग करें, नियमित आत्मचिंतन करें तथा जरूरतमंदों की निस्वार्थ सेवा करें।"
    },
    8: {
        "name": "अनुशासन और कर्म",
        "planet": "शनि",
        "strength": "धैर्य, जिम्मेदारी, प्रबंधन, मेहनत, न्यायप्रियता और दीर्घकालीन योजना।",
        "challenge": "कार्य में देरी, अत्यधिक जिम्मेदारी या परिणामों को लेकर चिंता।",
        "remedy": "शनिवार को जरूरतमंदों की सहायता करें, श्रम का सम्मान करें और अपने कार्यों में निरंतरता रखें।"
    },
    9: {
        "name": "साहस और सेवा",
        "planet": "मंगल",
        "strength": "साहस, ऊर्जा, नेतृत्व, परोपकार और कठिन परिस्थितियों में आगे बढ़ने की क्षमता।",
        "challenge": "जल्दबाजी, क्रोध या भावनाओं में तीव्र प्रतिक्रिया।",
        "remedy": "मंगलवार को हनुमान जी की उपासना करें, क्रोध पर नियंत्रण रखें और सेवा कार्यों में भाग लें।"
    }
}


PLANE_DETAILS = {
    "mental": {
        "name": "मानसिक तल",
        "numbers": [4, 9, 2],
        "description": "यह तल विचारशक्ति, योजना, विश्लेषण और मानसिक दृष्टिकोण से जुड़ा माना जाता है।"
    },
    "emotional": {
        "name": "भावनात्मक तल",
        "numbers": [3, 5, 7],
        "description": "यह तल भावनाओं, रचनात्मकता, अभिव्यक्ति और आंतरिक अनुभवों से संबंधित माना जाता है।"
    },
    "practical": {
        "name": "व्यावहारिक तल",
        "numbers": [8, 1, 6],
        "description": "यह तल कर्म, अनुशासन, व्यवहारिक निर्णय और जीवन में कार्यान्वयन से जुड़ा माना जाता है।"
    },
    "action": {
        "name": "क्रियात्मक तल",
        "numbers": [4, 3, 8],
        "description": "यह तल कार्य करने की क्षमता, व्यवस्था और प्रयासों को व्यवहार में लाने का संकेत माना जाता है।"
    },
    "willpower": {
        "name": "इच्छाशक्ति तल",
        "numbers": [9, 5, 1],
        "description": "यह तल संकल्प, आत्मबल, इच्छाशक्ति और लक्ष्य के प्रति प्रतिबद्धता से जुड़ा माना जाता है।"
    },
    "intellectual": {
        "name": "बौद्धिक तल",
        "numbers": [2, 7, 6],
        "description": "यह तल समझ, संवेदनशीलता, अंतर्ज्ञान और विचारों की गहराई से संबंधित माना जाता है।"
    }
}


def _parse_birth_date(day, month=None, year=None):
    """Accept date object, datetime object, or day/month/year."""

    if isinstance(day, datetime):
        return day.date()

    if isinstance(day, date):
        return day

    if month is None and year is None and isinstance(day, str):
        for fmt in ("%d-%m-%Y", "%d/%m/%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(day.strip(), fmt).date()
            except ValueError:
                pass

    if month is None or year is None:
        raise ValueError("जन्मतिथि दिन, महीना और वर्ष के रूप में दें।")

    return date(int(year), int(month), int(day))


def get_birth_digits(day, month=None, year=None):
    """Get all non-zero digits from date of birth."""

    dob = _parse_birth_date(day, month, year)
    digits = [int(x) for x in dob.strftime("%d%m%Y") if x != "0"]
    return digits


def get_number_counts(day, month=None, year=None):
    """Count appearances of numbers 1 to 9."""

    digits = get_birth_digits(day, month, year)
    counts = Counter(digits)

    return {
        number: counts.get(number, 0)
        for number in range(1, 10)
    }


def get_missing_numbers(day, month=None, year=None):
    counts = get_number_counts(day, month, year)
    return [
        number for number, count in counts.items()
        if count == 0
    ]


def get_repeated_numbers(day, month=None, year=None):
    counts = get_number_counts(day, month, year)

    return {
        number: count
        for number, count in counts.items()
        if count > 1
    }


def get_lo_shu_grid(day, month=None, year=None):
    """Create the traditional 3x3 Lo Shu grid."""

    counts = get_number_counts(day, month, year)

    grid = []

    for row in LO_SHU_LAYOUT:
        grid_row = []

        for number in row:
            count = counts[number]

            if count == 0:
                cell = str(number)
            else:
                cell = " ".join([str(number)] * count)

            grid_row.append({
                "number": number,
                "count": count,
                "value": cell,
                "present": count > 0
            })

        grid.append(grid_row)

    return grid


def get_grid_display(day, month=None, year=None):
    grid = get_lo_shu_grid(day, month, year)

    return [
        [
            cell["value"]
            for cell in row
        ]
        for row in grid
    ]


def get_missing_number_remedies(number):
    number = int(number)

    if number not in NUMBER_QUALITIES:
        raise ValueError("संख्या 1 से 9 के बीच होनी चाहिए।")

    profile = NUMBER_QUALITIES[number]

    return {
        "number": number,
        "quality": profile["name"],
        "planet": profile["planet"],
        "challenge": profile["challenge"],
        "remedy": profile["remedy"],
        "guidance": (
            f"अंक {number} से संबंधित गुणों को जीवन में "
            "सकारात्मक अभ्यास, धैर्य और निरंतर प्रयास से विकसित करें।"
        )
    }


def get_all_missing_remedies(day, month=None, year=None):
    missing = get_missing_numbers(day, month, year)

    return [
        get_missing_number_remedies(number)
        for number in missing
    ]


def get_repeated_number_insights(day, month=None, year=None):
    repeated = get_repeated_numbers(day, month, year)

    insights = []

    for number, count in repeated.items():
        profile = NUMBER_QUALITIES[number]

        insights.append({
            "number": number,
            "count": count,
            "quality": profile["name"],
            "strength": profile["strength"],
            "balance": profile["challenge"],
            "guidance": (
                f"अंक {number} की ऊर्जा का संतुलित उपयोग "
                "करना और व्यवहार में संयम बनाए रखना लाभकारी माना जाता है।"
            )
        })

    return insights


def get_plane_analysis(day, month=None, year=None):
    counts = get_number_counts(day, month, year)

    results = {}

    for key, plane in PLANE_DETAILS.items():
        numbers = plane["numbers"]

        present = [
            number for number in numbers
            if counts[number] > 0
        ]

        missing = [
            number for number in numbers
            if counts[number] == 0
        ]

        complete = len(missing) == 0

        if complete:
            status = "पूर्ण"
            interpretation = (
                "इस तल के तीनों अंक जन्मतिथि में उपस्थित हैं। "
                "परंपरागत Lo Shu व्याख्या में इसे संबंधित गुणों के "
                "समन्वय का संकेत माना जाता है।"
            )
        elif len(present) == 0:
            status = "तीनों अंक अनुपस्थित"
            interpretation = (
                "इस तल से जुड़े गुणों को सचेत अभ्यास और "
                "नियमितता के माध्यम से विकसित करने पर ध्यान दें।"
            )
        else:
            status = "आंशिक"
            interpretation = (
                "इस तल के कुछ अंक उपस्थित हैं। मौजूद गुणों को "
                "सुदृढ़ करते हुए अनुपस्थित अंकों से जुड़े पहलुओं "
                "पर भी ध्यान देना उपयोगी माना जाता है।"
            )

        results[key] = {
            "name": plane["name"],
            "numbers": numbers,
            "present": present,
            "missing": missing,
            "complete": complete,
            "status": status,
            "description": plane["description"],
            "interpretation": interpretation
        }

    return results


def analyze_lo_shu_grid(day, month=None, year=None):
    dob = _parse_birth_date(day, month, year)

    counts = get_number_counts(dob)
    missing = get_missing_numbers(dob)
    repeated = get_repeated_numbers(dob)

    return {
        "birth_date": dob.strftime("%d-%m-%Y"),
        "grid": get_lo_shu_grid(dob),
        "grid_display": get_grid_display(dob),
        "number_counts": counts,
        "missing_numbers": missing,
        "repeated_numbers": repeated,
        "planes": get_plane_analysis(dob),
        "missing_remedies": get_all_missing_remedies(dob),
        "repeated_insights": get_repeated_number_insights(dob)
    }


def generate_lo_shu_report(day, month=None, year=None, name=None):
    """Generate a detailed Hindi client-facing Lo Shu report."""

    analysis = analyze_lo_shu_grid(day, month, year)

    lines = []

    lines.append("LO SHU GRID NUMEROLOGY ANALYSIS")
    lines.append("=" * 45)

    if name:
        lines.append(f"नाम: {name}")

    lines.append(
        f"जन्मतिथि: {analysis['birth_date']}"
    )

    lines.append("")
    lines.append("1. LO SHU GRID")
    lines.append("-" * 35)

    for row in analysis["grid_display"]:
        lines.append(" | ".join(row))

    lines.append("")
    lines.append("2. उपस्थित अंकों का प्रभाव")
    lines.append("-" * 35)

    for number, count in analysis["number_counts"].items():
        if count > 0:
            profile = NUMBER_QUALITIES[number]

            lines.append(
                f"अंक {number} ({profile['name']}) "
                f"- {count} बार उपस्थित"
            )
            lines.append(
                f"गुण: {profile['strength']}"
            )

            if count > 1:
                lines.append(
                    f"विशेष संकेत: यह अंक {count} बार उपस्थित है। "
                    f"इससे जुड़े गुण अधिक प्रमुख माने जाते हैं। "
                    f"संतुलन: {profile['challenge']}"
                )

    lines.append("")
    lines.append("3. अनुपस्थित अंक एवं उपाय")
    lines.append("-" * 35)

    if analysis["missing_numbers"]:
        for item in analysis["missing_remedies"]:
            lines.append(
                f"अंक {item['number']} - {item['quality']}"
            )
            lines.append(
                f"ग्रह संबंध: {item['planet']}"
            )
            lines.append(
                f"ध्यान देने योग्य पक्ष: {item['challenge']}"
            )
            lines.append(
                f"उपाय: {item['remedy']}"
            )
            lines.append(
                f"मार्गदर्शन: {item['guidance']}"
            )
            lines.append("")
    else:
        lines.append(
            "जन्मतिथि के सभी नौ अंक Lo Shu Grid में उपस्थित हैं। "
            "इन गुणों का संतुलित उपयोग बनाए रखना महत्वपूर्ण माना जाता है।"
        )

    lines.append("")
    lines.append("4. दोहराए गए अंकों का विश्लेषण")
    lines.append("-" * 35)

    if analysis["repeated_insights"]:
        for item in analysis["repeated_insights"]:
            lines.append(
                f"अंक {item['number']} - {item['quality']} "
                f"({item['count']} बार)"
            )
            lines.append(
                f"प्रमुख गुण: {item['strength']}"
            )
            lines.append(
                f"संतुलन का पक्ष: {item['balance']}"
            )
            lines.append(
                f"मार्गदर्शन: {item['guidance']}"
            )
            lines.append("")
    else:
        lines.append(
            "जन्मतिथि में कोई अंक एक से अधिक बार उपस्थित नहीं है।"
        )

    lines.append("")
    lines.append("5. Lo Shu Planes Analysis")
    lines.append("-" * 35)

    for plane in analysis["planes"].values():
        lines.append(
            f"{plane['name']} - {plane['status']}"
        )
        lines.append(plane["description"])
        lines.append(plane["interpretation"])
        lines.append(
            f"उपस्थित अंक: {plane['present']}"
        )
        lines.append(
            f"अनुपस्थित अंक: {plane['missing']}"
        )
        lines.append("")

    lines.append("")
    lines.append("6. समग्र मार्गदर्शन")
    lines.append("-" * 35)
    lines.append(
        "Lo Shu Grid व्यक्ति के स्वभाव, गुणों और जीवन में "
        "संतुलन के विभिन्न पहलुओं को पारंपरिक अंक ज्योतिष "
        "के दृष्टिकोण से समझने का एक माध्यम है।"
    )
    lines.append(
        "जन्मतिथि में उपस्थित अंकों के सकारात्मक गुणों को "
        "विकसित करें और अनुपस्थित अंकों से जुड़े गुणों पर "
        "नियमित अभ्यास के माध्यम से कार्य करें।"
    )

    return "\n".join(lines)


def get_lo_shu_summary(day, month=None, year=None):
    analysis = analyze_lo_shu_grid(day, month, year)

    return {
        "birth_date": analysis["birth_date"],
        "missing_numbers": analysis["missing_numbers"],
        "repeated_numbers": analysis["repeated_numbers"],
        "present_numbers": [
            number
            for number, count in analysis["number_counts"].items()
            if count > 0
        ],
        "complete_planes": [
            plane["name"]
            for plane in analysis["planes"].values()
            if plane["complete"]
        ]
    }


def validate_birth_date(day, month=None, year=None):
    try:
        _parse_birth_date(day, month, year)
        return True
    except (ValueError, TypeError, OverflowError):
        return False
