
# ============================================================
# ASTROVEDA - ADVANCED NAME NUMEROLOGY ENGINE
# File: core/name_numerology.py
# ============================================================

import re
from collections import Counter


# ============================================================
# 1. PYTHAGOREAN NUMBER CHART
# ============================================================

PYTHAGOREAN_MAP = {
    "A": 1, "J": 1, "S": 1,
    "B": 2, "K": 2, "T": 2,
    "C": 3, "L": 3, "U": 3,
    "D": 4, "M": 4, "V": 4,
    "E": 5, "N": 5, "W": 5,
    "F": 6, "O": 6, "X": 6,
    "G": 7, "P": 7, "Y": 7,
    "H": 8, "Q": 8, "Z": 8,
    "I": 9, "R": 9
}


# ============================================================
# 2. CHALDEAN NUMBER CHART
# ============================================================

CHALDEAN_MAP = {
    "A": 1, "I": 1, "J": 1, "Q": 1, "Y": 1,
    "B": 2, "K": 2, "R": 2,
    "C": 3, "G": 3, "L": 3, "S": 3,
    "D": 4, "M": 4, "T": 4,
    "E": 5, "H": 5, "N": 5, "X": 5,
    "U": 6, "V": 6, "W": 6,
    "O": 7, "Z": 7,
    "F": 8, "P": 8
}


# ============================================================
# 3. PYTHAGOREAN NUMBER MEANINGS
# ============================================================

PYTHAGOREAN_MEANINGS = {
    1: {
        "title": "नेतृत्व और स्वतंत्रता",
        "personality": "यह अंक नेतृत्व, आत्मविश्वास, स्वतंत्र सोच और अपनी पहचान स्थापित करने की इच्छा से जुड़ा माना जाता है।",
        "career": "प्रबंधन, उद्यमिता, प्रशासन, नेतृत्व और स्वतंत्र व्यवसाय।",
        "relationship": "सम्मान, विश्वास और व्यक्तिगत स्वतंत्रता को महत्व देना।",
        "advice": "आत्मविश्वास के साथ विनम्रता और सहयोग बनाए रखें।"
    },
    2: {
        "title": "सहयोग और संवेदनशीलता",
        "personality": "यह अंक सहयोग, कूटनीति, संवेदनशीलता और सामंजस्य की भावना से जुड़ा माना जाता है।",
        "career": "काउंसलिंग, शिक्षण, कला, जनसंपर्क और सहयोग आधारित कार्य।",
        "relationship": "भावनात्मक जुड़ाव, विश्वास और आपसी समझ।",
        "advice": "दूसरों की भावनाओं के साथ अपने आत्मसम्मान का भी ध्यान रखें।"
    },
    3: {
        "title": "रचनात्मकता और अभिव्यक्ति",
        "personality": "यह अंक ज्ञान, रचनात्मकता, संवाद और सकारात्मक अभिव्यक्ति से जुड़ा माना जाता है।",
        "career": "लेखन, मीडिया, शिक्षा, कला, प्रशिक्षण और संचार।",
        "relationship": "खुला संवाद, प्रसन्नता और विचारों की साझेदारी।",
        "advice": "प्रतिभा को निरंतरता और अनुशासन के साथ आगे बढ़ाएँ।"
    },
    4: {
        "title": "व्यवस्था और अनुशासन",
        "personality": "यह अंक व्यावहारिक सोच, संगठन, स्थिरता और मेहनत से जुड़ा माना जाता है।",
        "career": "तकनीक, प्रबंधन, निर्माण, प्रशासन और योजना।",
        "relationship": "विश्वास, स्थिरता और जिम्मेदारी।",
        "advice": "अनुशासन के साथ बदलाव के लिए भी खुले रहें।"
    },
    5: {
        "title": "स्वतंत्रता और परिवर्तन",
        "personality": "यह अंक जिज्ञासा, संवाद, अनुकूलन क्षमता और नए अनुभवों से जुड़ा माना जाता है।",
        "career": "व्यापार, मार्केटिंग, मीडिया, यात्रा और संचार।",
        "relationship": "मित्रता, संवाद और व्यक्तिगत स्वतंत्रता।",
        "advice": "नई संभावनाओं के साथ निरंतरता बनाए रखें।"
    },
    6: {
        "title": "प्रेम और जिम्मेदारी",
        "personality": "यह अंक प्रेम, सौंदर्य, परिवार, सामंजस्य और जिम्मेदारी से जुड़ा माना जाता है।",
        "career": "डिजाइन, कला, शिक्षा, परामर्श और सेवा क्षेत्र।",
        "relationship": "समर्पण, अपनापन और भावनात्मक सुरक्षा।",
        "advice": "दूसरों की देखभाल के साथ स्वयं की आवश्यकताओं को भी महत्व दें।"
    },
    7: {
        "title": "ज्ञान और आत्मचिंतन",
        "personality": "यह अंक शोध, विश्लेषण, आत्मचिंतन और गहन ज्ञान की खोज से जुड़ा माना जाता है।",
        "career": "अनुसंधान, तकनीक, लेखन, शिक्षा और विश्लेषण।",
        "relationship": "मानसिक जुड़ाव, विश्वास और व्यक्तिगत स्थान।",
        "advice": "ज्ञान के साथ सामाजिक सहभागिता भी बनाए रखें।"
    },
    8: {
        "title": "महत्वाकांक्षा और प्रबंधन",
        "personality": "यह अंक अनुशासन, जिम्मेदारी, प्रबंधन और दीर्घकालीन उपलब्धियों से जुड़ा माना जाता है।",
        "career": "वित्त, प्रशासन, उद्योग, प्रबंधन और व्यवसाय।",
        "relationship": "निष्ठा, स्थिरता और जिम्मेदारी।",
        "advice": "महत्वाकांक्षा के साथ धैर्य और भावनात्मक संतुलन रखें।"
    },
    9: {
        "title": "साहस और मानवता",
        "personality": "यह अंक साहस, ऊर्जा, उदारता, सेवा और व्यापक दृष्टिकोण से जुड़ा माना जाता है।",
        "career": "सामाजिक कार्य, नेतृत्व, शिक्षा, सेवा और रचनात्मक क्षेत्र।",
        "relationship": "समर्पण, स्पष्टता और सहानुभूति।",
        "advice": "अपनी ऊर्जा को सकारात्मक और समाजोपयोगी दिशा दें।"
    }
}


# ============================================================
# 4. CHALDEAN NUMBER MEANINGS
# ============================================================

CHALDEAN_MEANINGS = {
    1: "नेतृत्व, मौलिकता, आत्मविश्वास और स्वतंत्र पहचान।",
    2: "सहयोग, संवेदनशीलता, कूटनीति और कल्पनाशीलता।",
    3: "रचनात्मकता, ज्ञान, संवाद और अभिव्यक्ति।",
    4: "व्यावहारिकता, अनुशासन और अलग दृष्टिकोण।",
    5: "बुद्धिमत्ता, संवाद, स्वतंत्रता और अनुकूलन क्षमता।",
    6: "प्रेम, सौंदर्य, परिवार और सामंजस्य।",
    7: "आत्मचिंतन, अंतर्ज्ञान, शोध और आध्यात्मिक खोज।",
    8: "कर्म, महत्वाकांक्षा, जिम्मेदारी और प्रबंधन।",
    9: "साहस, ऊर्जा, सेवा और मानवता।"
}


# ============================================================
# 5. CHALDEAN COMPOUND NUMBER MEANINGS
# ============================================================

CHALDEAN_COMPOUND_MEANINGS = {
    10: "परंपरागत रूप से यह अंक अवसर, पहचान और नए चक्र की शुरुआत से जुड़ा माना जाता है।",
    11: "यह अंक अंतर्ज्ञान, संवेदनशीलता और चुनौतियों के बीच संतुलन से जोड़ा जाता है।",
    12: "यह अंक त्याग, अनुभव और दृष्टिकोण में परिवर्तन की सीख से जुड़ा माना जाता है।",
    13: "यह अंक परिवर्तन, पुनर्निर्माण और अनुशासित प्रयास का प्रतीक माना जाता है।",
    14: "यह अंक परिवर्तन, स्वतंत्रता और विवेकपूर्ण निर्णय से जुड़ा माना जाता है।",
    15: "यह अंक आकर्षण, संवाद, रचनात्मकता और प्रभावशाली व्यक्तित्व से जुड़ा माना जाता है।",
    16: "यह अंक आत्मचिंतन, पुराने ढाँचे में परिवर्तन और नई समझ से जुड़ा माना जाता है।",
    17: "यह अंक आशा, प्रतिष्ठा और दीर्घकालीन उपलब्धियों से जोड़ा जाता है।",
    18: "यह अंक भावनात्मक अनुभव, संघर्ष और विवेकपूर्ण निर्णय की सीख से जुड़ा माना जाता है।",
    19: "यह अंक आत्मविश्वास, स्वतंत्रता और उपलब्धि से जुड़ा माना जाता है।",
    20: "यह अंक जागरूकता, नई समझ और जीवन में पुनर्मूल्यांकन से जुड़ा माना जाता है।",
    21: "यह अंक सफलता, रचनात्मकता और उपलब्धियों से जोड़ा जाता है।",
    22: "यह अंक योजना, जिम्मेदारी और व्यावहारिक निर्णय से जुड़ा माना जाता है।",
    23: "यह अंक सहयोग, अवसर और संवाद कौशल से जुड़ा माना जाता है।",
    24: "यह अंक संबंधों, सहयोग और सामाजिक समर्थन से जुड़ा माना जाता है।",
    25: "यह अंक अनुभव, ज्ञान और विवेकपूर्ण निर्णय से जुड़ा माना जाता है।",
    26: "यह अंक आर्थिक जिम्मेदारी, साझेदारी और योजनाबद्ध प्रयास की सीख से जोड़ा जाता है।",
    27: "यह अंक ज्ञान, नेतृत्व, उदारता और व्यापक दृष्टिकोण से जुड़ा माना जाता है।",
    28: "यह अंक स्वतंत्रता, साझेदारी और आर्थिक निर्णयों में सावधानी की सीख से जुड़ा माना जाता है।",
    29: "यह अंक भावनात्मक समझ, विश्वास और संबंधों में विवेक से जुड़ा माना जाता है।",
    30: "यह अंक रचनात्मकता, विचार और अभिव्यक्ति से जुड़ा माना जाता है।",
    31: "यह अंक स्वतंत्र विचार, मौलिकता और आत्मचिंतन से जुड़ा माना जाता है।",
    32: "यह अंक संवाद, रचनात्मकता और सहयोग से जुड़ा माना जाता है।",
    33: "यह अंक करुणा, जिम्मेदारी और सेवा भावना से जुड़ा माना जाता है।",
    34: "यह अंक ज्ञान, अनुभव और व्यावहारिक सोच से जुड़ा माना जाता है।",
    35: "यह अंक संवाद, परिवर्तन और स्वतंत्र विचार से जुड़ा माना जाता है।",
    36: "यह अंक रचनात्मकता, परिवार और सेवा से जुड़ा माना जाता है।",
    37: "यह अंक अंतर्ज्ञान, ज्ञान और स्वतंत्र सोच से जुड़ा माना जाता है।",
    38: "यह अंक जिम्मेदारी, संगठन और आर्थिक अनुशासन से जुड़ा माना जाता है।",
    39: "यह अंक रचनात्मक अभिव्यक्ति, सेवा और नेतृत्व से जुड़ा माना जाता है।",
    40: "यह अंक आत्ममंथन, योजना और स्थिर प्रयास से जुड़ा माना जाता है।",
    41: "यह अंक मौलिकता, संवाद और नई दिशा से जुड़ा माना जाता है।",
    42: "यह अंक सहयोग, सामंजस्य और व्यावहारिक समझ से जुड़ा माना जाता है।",
    43: "यह अंक परिवर्तन, अनुशासन और अनुभव से सीखने से जुड़ा माना जाता है।",
    44: "यह अंक संगठन, निर्माण और जिम्मेदारी से जुड़ा माना जाता है।",
    45: "यह अंक संवाद, रचनात्मकता और प्रगति से जुड़ा माना जाता है।",
    46: "यह अंक परिवार, जिम्मेदारी और सामंजस्य से जुड़ा माना जाता है।",
    47: "यह अंक शोध, ज्ञान और आत्मचिंतन से जुड़ा माना जाता है।",
    48: "यह अंक परिश्रम, प्रबंधन और दीर्घकालीन योजना से जुड़ा माना जाता है।",
    49: "यह अंक साहस, सेवा और आत्मनिर्भरता से जुड़ा माना जाता है।"
}


# ============================================================
# 6. NAME CLEANING
# ============================================================

def clean_name(name):

    if not isinstance(name, str):
        raise TypeError("नाम टेक्स्ट के रूप में दर्ज करें।")

    cleaned = re.sub(r"[^A-Za-z]", "", name.upper())

    if not cleaned:
        raise ValueError(
            "कृपया English alphabet में नाम दर्ज करें।"
        )

    return cleaned


# ============================================================
# 7. NUMBER REDUCTION
# ============================================================

def reduce_name_number(number, preserve_master=False):

    number = abs(int(number))

    while number > 9:

        if preserve_master and number in (11, 22, 33):
            return number

        number = sum(
            int(digit)
            for digit in str(number)
        )

    return number


# ============================================================
# 8. PYTHAGOREAN NAME CALCULATION
# ============================================================

def calculate_pythagorean_name(name):

    cleaned = clean_name(name)

    letter_values = [
        PYTHAGOREAN_MAP[letter]
        for letter in cleaned
    ]

    total = sum(letter_values)

    final_number = reduce_name_number(
        total,
        preserve_master=True
    )

    return {
        "system": "Pythagorean",
        "original_name": name,
        "cleaned_name": cleaned,
        "letter_values": letter_values,
        "total": total,
        "name_number": final_number,
        "reduced_number": reduce_name_number(total)
    }


# ============================================================
# 9. CHALDEAN NAME CALCULATION
# ============================================================

def calculate_chaldean_name(name):

    cleaned = clean_name(name)

    letter_values = [
        CHALDEAN_MAP[letter]
        for letter in cleaned
    ]

    total = sum(letter_values)

    final_number = reduce_name_number(
        total,
        preserve_master=False
    )

    return {
        "system": "Chaldean",
        "original_name": name,
        "cleaned_name": cleaned,
        "letter_values": letter_values,
        "total": total,
        "compound_number": total,
        "name_number": final_number,
        "compound_meaning": CHALDEAN_COMPOUND_MEANINGS.get(
            total,
            "इस संयुक्त अंक की विस्तृत व्याख्या के लिए व्यक्तिगत अध्ययन आवश्यक है।"
        ),
        "meaning": CHALDEAN_MEANINGS.get(
            final_number,
            ""
        )
    }


# ============================================================
# 10. VOWEL AND CONSONANT ANALYSIS
# ============================================================

VOWELS = set("AEIOU")


def calculate_vowel_number(name, system="pythagorean"):

    cleaned = clean_name(name)

    mapping = (
        PYTHAGOREAN_MAP
        if system.lower() == "pythagorean"
        else CHALDEAN_MAP
    )

    total = sum(
        mapping[letter]
        for letter in cleaned
        if letter in VOWELS
    )

    return {
        "total": total,
        "number": reduce_name_number(total, preserve_master=True)
    }


def calculate_consonant_number(name, system="pythagorean"):

    cleaned = clean_name(name)

    mapping = (
        PYTHAGOREAN_MAP
        if system.lower() == "pythagorean"
        else CHALDEAN_MAP
    )

    total = sum(
        mapping[letter]
        for letter in cleaned
        if letter not in VOWELS
    )

    return {
        "total": total,
        "number": reduce_name_number(total, preserve_master=True)
    }


# ============================================================
# 11. GET NAME NUMBER PROFILE
# ============================================================

def get_name_number_profile(number):

    number = reduce_name_number(number, preserve_master=False)

    return PYTHAGOREAN_MEANINGS.get(number)


# ============================================================
# 12. COMPLETE NAME ANALYSIS
# ============================================================

def generate_name_analysis(name):

    pythagorean = calculate_pythagorean_name(name)
    chaldean = calculate_chaldean_name(name)

    vowel = calculate_vowel_number(name)
    consonant = calculate_consonant_number(name)

    pythagorean_profile = get_name_number_profile(
        pythagorean["name_number"]
    )

    chaldean_profile = get_name_number_profile(
        chaldean["name_number"]
    )

    return {
        "name": name,
        "pythagorean": pythagorean,
        "chaldean": chaldean,
        "vowel_analysis": vowel,
        "consonant_analysis": consonant,
        "pythagorean_profile": pythagorean_profile,
        "chaldean_profile": chaldean_profile
    }


# ============================================================
# 13. NAME AND BIRTH NUMBER COMPARISON
# ============================================================

def compare_name_with_birth_numbers(
    name_number,
    mulank,
    bhagyank
):

    name_number = reduce_name_number(
        name_number,
        preserve_master=False
    )

    mulank = reduce_name_number(
        mulank,
        preserve_master=False
    )

    bhagyank = reduce_name_number(
        bhagyank,
        preserve_master=False
    )

    comparison = []

    if name_number == mulank:
        comparison.append(
            "नामांक और मूलांक समान हैं। पारंपरिक व्याख्या में इसे व्यक्तित्व की अभिव्यक्ति और जन्म स्वभाव के बीच समानता के रूप में देखा जाता है।"
        )

    if name_number == bhagyank:
        comparison.append(
            "नामांक और भाग्यांक समान हैं। पारंपरिक व्याख्या में इसे नाम की अभिव्यक्ति और जीवन दिशा के बीच सामंजस्य के रूप में देखा जाता है।"
        )

    if name_number != mulank and name_number != bhagyank:
        comparison.append(
            "नामांक, मूलांक और भाग्यांक अलग हैं। तीनों अंकों की व्याख्या को संयुक्त रूप से समझना उपयोगी रहेगा।"
        )

    return {
        "name_number": name_number,
        "mulank": mulank,
        "bhagyank": bhagyank,
        "observations": comparison
    }


# ============================================================
# 14. NAME REPORT
# ============================================================

def generate_name_report(name):

    result = generate_name_analysis(name)

    p = result["pythagorean"]
    c = result["chaldean"]

    report = []

    report.append("ASTROVEDA")
    report.append("व्यक्तिगत नामांक विश्लेषण")
    report.append("=" * 55)

    report.append(f"नाम: {name}")

    report.append("\n1. PYTHAGOREAN NAME NUMEROLOGY")
    report.append("-" * 40)
    report.append(f"नामांक: {p['name_number']}")
    report.append(f"कुल योग: {p['total']}")

    p_profile = result["pythagorean_profile"]

    report.append(f"अंक का प्रभाव: {p_profile['title']}")
    report.append(p_profile["personality"])

    report.append(f"करियर: {p_profile['career']}")
    report.append(f"संबंध: {p_profile['relationship']}")
    report.append(f"मार्गदर्शन: {p_profile['advice']}")

    report.append("\n2. CHALDEAN NAME NUMEROLOGY")
    report.append("-" * 40)
    report.append(f"नामांक: {c['name_number']}")
    report.append(f"संयुक्त अंक: {c['compound_number']}")
    report.append(c["compound_meaning"])
    report.append(c["meaning"])

    report.append("\n3. INNER EXPRESSION / VOWEL NUMBER")
    report.append("-" * 40)
    report.append(
        f"स्वर आधारित अंक: {result['vowel_analysis']['number']}"
    )

    report.append("\n4. OUTER EXPRESSION / CONSONANT NUMBER")
    report.append("-" * 40)
    report.append(
        f"व्यंजन आधारित अंक: {result['consonant_analysis']['number']}"
    )

    report.append("\n" + "=" * 55)
    report.append("ASTROVEDA - Name Numerology Analysis")
    report.append(
        "यह व्याख्या पारंपरिक अंक ज्योतिष की मान्यताओं पर आधारित है।"
    )

    return "\n".join(report)


# ============================================================
# 15. NAME SPELLING COMPARISON
# ============================================================

def compare_name_spellings(names):

    if not isinstance(names, (list, tuple)) or not names:
        raise ValueError("कम से कम एक नाम दर्ज करें।")

    results = []

    for name in names:

        p = calculate_pythagorean_name(name)
        c = calculate_chaldean_name(name)

        results.append({
            "name": name,
            "pythagorean_number": p["name_number"],
            "pythagorean_total": p["total"],
            "chaldean_number": c["name_number"],
            "chaldean_total": c["total"],
            "chaldean_compound": c["compound_number"]
        })

    return results


# ============================================================
# 16. VALIDATION
# ============================================================

def validate_name(name):

    try:
        cleaned = clean_name(name)

        return {
            "valid": True,
            "cleaned_name": cleaned,
            "message": "नाम सफलतापूर्वक सत्यापित हुआ।"
        }

    except (TypeError, ValueError) as error:

        return {
            "valid": False,
            "cleaned_name": "",
            "message": str(error)
        }


# ============================================================
# END OF ASTROVEDA NAME NUMEROLOGY ENGINE
# ============================================================
