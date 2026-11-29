
# ============================================================
# ASTROVEDA - NUMEROLOGY COMPATIBILITY ENGINE
# File: core/compatibility.py
# ============================================================


# ============================================================
# 1. NUMBER PERSONALITY
# ============================================================

NUMBER_PERSONALITY = {
    1: "नेतृत्व, आत्मनिर्भरता और महत्वाकांक्षा",
    2: "संवेदनशीलता, सहयोग और भावनात्मक समझ",
    3: "ज्ञान, रचनात्मकता और अभिव्यक्ति",
    4: "अनुशासन, व्यावहारिकता और स्थिरता",
    5: "स्वतंत्रता, संवाद और परिवर्तन",
    6: "प्रेम, जिम्मेदारी और सामंजस्य",
    7: "आत्मचिंतन, शोध और आध्यात्मिक रुचि",
    8: "महत्वाकांक्षा, कर्म और प्रबंधन",
    9: "साहस, ऊर्जा और सेवा भावना"
}


# ============================================================
# 2. NUMBER COMPATIBILITY MATRIX
# ============================================================
# Values:
#  2 = अधिक अनुकूल
#  1 = सामान्य / संतुलन आवश्यक
#  0 = चुनौतीपूर्ण
#
# यह पारंपरिक अंक ज्योतिष आधारित व्याख्यात्मक ढाँचा है।
# ============================================================

COMPATIBILITY_MATRIX = {
    1: {1: 1, 2: 2, 3: 2, 4: 0, 5: 1, 6: 1, 7: 1, 8: 0, 9: 2},
    2: {1: 2, 2: 1, 3: 1, 4: 1, 5: 0, 6: 2, 7: 2, 8: 1, 9: 1},
    3: {1: 2, 2: 1, 3: 2, 4: 0, 5: 2, 6: 1, 7: 1, 8: 1, 9: 2},
    4: {1: 0, 2: 1, 3: 0, 4: 1, 5: 1, 6: 1, 7: 0, 8: 2, 9: 1},
    5: {1: 1, 2: 0, 3: 2, 4: 1, 5: 2, 6: 1, 7: 1, 8: 1, 9: 1},
    6: {1: 1, 2: 2, 3: 1, 4: 1, 5: 1, 6: 2, 7: 1, 8: 1, 9: 2},
    7: {1: 1, 2: 2, 3: 1, 4: 0, 5: 1, 6: 1, 7: 2, 8: 1, 9: 1},
    8: {1: 0, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 1, 8: 2, 9: 1},
    9: {1: 2, 2: 1, 3: 2, 4: 1, 5: 1, 6: 2, 7: 1, 8: 1, 9: 2}
}


# ============================================================
# 3. COMPATIBILITY LEVELS
# ============================================================

COMPATIBILITY_LEVELS = {
    2: {
        "label": "अधिक अनुकूल",
        "description": "दोनों अंकों के स्वभाव में सहयोग, समझ और सकारात्मक तालमेल की संभावनाएँ मानी जाती हैं।"
    },
    1: {
        "label": "संतुलित अनुकूलता",
        "description": "संबंध में अच्छे तालमेल की संभावनाएँ हैं। आपसी समझ, संवाद और समायोजन महत्वपूर्ण रहेंगे।"
    },
    0: {
        "label": "चुनौतीपूर्ण अनुकूलता",
        "description": "दोनों के स्वभाव और प्राथमिकताओं में अंतर हो सकता है। धैर्य, सम्मान और स्पष्ट संवाद से संतुलन बनाया जा सकता है।"
    }
}


# ============================================================
# 4. RELATIONSHIP-WISE GUIDANCE
# ============================================================

RELATIONSHIP_GUIDANCE = {

    "love": {
        "title": "प्रेम संबंध अनुकूलता",
        "focus": "भावनात्मक जुड़ाव, विश्वास, सम्मान और संवाद",
        "advice": [
            "एक-दूसरे की भावनाओं और विचारों का सम्मान करें।",
            "अपनी अपेक्षाएँ स्पष्ट रूप से व्यक्त करें।",
            "व्यक्तिगत स्वतंत्रता और साथ बिताए समय में संतुलन रखें।",
            "मतभेद होने पर धैर्यपूर्वक बातचीत करें।"
        ]
    },

    "marriage": {
        "title": "विवाह अनुकूलता",
        "focus": "जीवन दृष्टिकोण, जिम्मेदारी, परिवार और आपसी सहयोग",
        "advice": [
            "जीवन के महत्वपूर्ण निर्णय मिलकर लें।",
            "आर्थिक जिम्मेदारियों को स्पष्ट रूप से समझें।",
            "परिवार और व्यक्तिगत जीवन में संतुलन रखें।",
            "एक-दूसरे के स्वभाव और प्राथमिकताओं को स्वीकार करें।"
        ]
    },

    "friendship": {
        "title": "मित्रता अनुकूलता",
        "focus": "विश्वास, सहयोग, विचारों की समानता और आपसी सम्मान",
        "advice": [
            "मित्रता में ईमानदारी और भरोसा बनाए रखें।",
            "एक-दूसरे की अलग-अलग रुचियों का सम्मान करें।",
            "कठिन समय में सहयोग और सकारात्मक संवाद रखें।"
        ]
    },

    "business": {
        "title": "व्यवसाय अनुकूलता",
        "focus": "कार्यशैली, नेतृत्व, निर्णय क्षमता और आर्थिक दृष्टिकोण",
        "advice": [
            "व्यवसाय की जिम्मेदारियाँ पहले से निर्धारित करें।",
            "निवेश और लाभ से जुड़े निर्णय लिखित रूप में रखें।",
            "एक-दूसरे की विशेषज्ञता और कार्यशैली का सम्मान करें।",
            "महत्वपूर्ण निर्णय आपसी सहमति से लें।"
        ]
    },

    "partnership": {
        "title": "साझेदारी अनुकूलता",
        "focus": "सहयोग, भरोसा, जिम्मेदारी और दीर्घकालीन लक्ष्य",
        "advice": [
            "दोनों के लक्ष्य और अपेक्षाएँ स्पष्ट रखें।",
            "जिम्मेदारियों का उचित विभाजन करें।",
            "मतभेदों का समाधान बातचीत से करें।",
            "पारदर्शिता और जवाबदेही बनाए रखें।"
        ]
    }
}


# ============================================================
# 5. NUMBER REDUCTION
# ============================================================

def reduce_number(number):
    number = abs(int(number))

    while number > 9:
        number = sum(int(digit) for digit in str(number))

    return number


# ============================================================
# 6. VALIDATE NUMBER
# ============================================================

def validate_number(number):
    try:
        number = int(number)

        if number in (11, 22, 33):
            return True, number

        if 1 <= number <= 9:
            return True, number

        return False, "अंक 1 से 9 या 11, 22, 33 होना चाहिए।"

    except (ValueError, TypeError):
        return False, "कृपया मान्य अंक दर्ज करें।"


# ============================================================
# 7. GET ROOT NUMBER
# ============================================================

def get_root_number(number):
    number = int(number)

    if number in (11, 22, 33):
        return reduce_number(number)

    return reduce_number(number)


# ============================================================
# 8. GET COMPATIBILITY SCORE
# ============================================================

def get_compatibility_score(number1, number2):

    valid1, value1 = validate_number(number1)
    valid2, value2 = validate_number(number2)

    if not valid1:
        raise ValueError(value1)

    if not valid2:
        raise ValueError(value2)

    root1 = get_root_number(value1)
    root2 = get_root_number(value2)

    score = COMPATIBILITY_MATRIX[root1][root2]

    return {
        "number1": value1,
        "number2": value2,
        "root1": root1,
        "root2": root2,
        "score": score,
        "level": COMPATIBILITY_LEVELS[score]["label"],
        "description": COMPATIBILITY_LEVELS[score]["description"]
    }


# ============================================================
# 9. PERSONALITY COMPARISON
# ============================================================

def compare_personalities(number1, number2):

    root1 = get_root_number(number1)
    root2 = get_root_number(number2)

    return {
        "first_number": {
            "number": number1,
            "personality": NUMBER_PERSONALITY[root1]
        },
        "second_number": {
            "number": number2,
            "personality": NUMBER_PERSONALITY[root2]
        }
    }


# ============================================================
# 10. RELATIONSHIP ANALYSIS
# ============================================================

def analyze_relationship(number1, number2, relationship="love"):

    if relationship not in RELATIONSHIP_GUIDANCE:
        raise ValueError(
            "Relationship love, marriage, friendship, business या partnership होना चाहिए।"
        )

    compatibility = get_compatibility_score(number1, number2)
    personalities = compare_personalities(number1, number2)

    guidance = RELATIONSHIP_GUIDANCE[relationship]

    return {
        "number1": compatibility["number1"],
        "number2": compatibility["number2"],
        "relationship": relationship,
        "relationship_title": guidance["title"],
        "compatibility_level": compatibility["level"],
        "compatibility_score": compatibility["score"],
        "description": compatibility["description"],
        "first_personality": personalities["first_number"]["personality"],
        "second_personality": personalities["second_number"]["personality"],
        "focus": guidance["focus"],
        "advice": guidance["advice"]
    }


# ============================================================
# 11. MASTER NUMBER ANALYSIS
# ============================================================

def analyze_master_compatibility(number1, number2):

    result = get_compatibility_score(number1, number2)

    master_details = []

    for number in (int(number1), int(number2)):

        if number == 11:
            master_details.append(
                "मास्टर 11: अंतर्ज्ञान, प्रेरणा और संवेदनशीलता।"
            )

        elif number == 22:
            master_details.append(
                "मास्टर 22: निर्माण, संगठन और बड़े लक्ष्यों की क्षमता।"
            )

        elif number == 33:
            master_details.append(
                "मास्टर 33: करुणा, सेवा और मार्गदर्शन की भावना।"
            )

    result["master_number_insights"] = master_details

    return result


# ============================================================
# 12. COMPLETE COMPATIBILITY REPORT
# ============================================================
def generate_compatibility_report(
    person1_name,
    person2_name,
    number1,
    number2,
    relationship="love"
):

    result = analyze_relationship(
        number1,
        number2,
        relationship
    )

    report = f"""
    COMPATIBILITY REPORT

    Person 1: {person1_name}
    Number 1: {number1}

    Person 2: {person2_name}
    Number 2: {number2}

    Relationship: {relationship}

    {result}
    """

    return report

    report.append("ASTROVEDA")
    report.append("व्यक्तिगत अंक ज्योतिष अनुकूलता रिपोर्ट")
    report.append("=" * 55)

    report.append(f"प्रथम व्यक्ति: {person1_name}")
    report.append(f"द्वितीय व्यक्ति: {person2_name}")

    report.append(f"प्रथम अंक: {number1}")
    report.append(f"द्वितीय अंक: {number2}")

    report.append("\n1. संबंध का प्रकार")
    report.append("-" * 40)
    report.append(result["relationship_title"])

    report.append("\n2. प्रथम व्यक्ति का स्वभाव")
    report.append("-" * 40)
    report.append(result["first_personality"])

    report.append("\n3. द्वितीय व्यक्ति का स्वभाव")
    report.append("-" * 40)
    report.append(result["second_personality"])

    report.append("\n4. अंक अनुकूलता")
    report.append("-" * 40)
    report.append(f"अनुकूलता स्तर: {result['compatibility_level']}")
    report.append(result["description"])

    report.append("\n5. संबंध का प्रमुख आधार")
    report.append("-" * 40)
    report.append(result["focus"])

    report.append("\n6. संबंध सुधार के लिए मार्गदर्शन")
    report.append("-" * 40)

    for item in result["advice"]:
        report.append(f"• {item}")

    report.append("\n" + "=" * 55)
    report.append("ASTROVEDA - Numerology Compatibility")

    report.append(
        "यह विश्लेषण पारंपरिक अंक ज्योतिष की मान्यताओं पर आधारित है। "
        "वास्तविक संबंधों की सफलता आपसी सम्मान, संवाद, व्यवहार "
        "और व्यक्तिगत निर्णयों पर निर्भर करती है।"
    )

    return "\n".join(report)


# ============================================================
# 13. QUICK COMPATIBILITY SUMMARY
# ============================================================

def get_compatibility_summary(number1, number2):

    result = get_compatibility_score(number1, number2)

    return {
        "number1": result["number1"],
        "number2": result["number2"],
        "compatibility": result["level"],
        "description": result["description"]
    }


# ============================================================
# 14. GET ALL RELATIONSHIP TYPES
# ============================================================

def get_relationship_types():

    return {
        key: value["title"]
        for key, value in RELATIONSHIP_GUIDANCE.items()
    }


# ============================================================
# END OF ASTROVEDA COMPATIBILITY ENGINE
# ============================================================
