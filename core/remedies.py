
REMEDIES = {
    1: {
        "focus": "Confidence and leadership",
        "suggestions": [
            "Practice daily planning.",
            "Take responsibility for one meaningful task.",
            "Spend time in morning sunlight."
        ],
        "affirmation": "I act with confidence and clarity."
    },
    2: {
        "focus": "Peace and emotional balance",
        "suggestions": [
            "Practice mindful breathing.",
            "Maintain a balanced daily routine.",
            "Make time for creative activities."
        ],
        "affirmation": "I welcome peace and balance."
    },
    3: {
        "focus": "Creativity and expression",
        "suggestions": [
            "Read or learn something new daily.",
            "Practice writing or communication.",
            "Share your creative ideas."
        ],
        "affirmation": "I express my ideas with confidence."
    },
    4: {
        "focus": "Discipline and stability",
        "suggestions": [
            "Create a practical daily schedule.",
            "Break large goals into small tasks.",
            "Keep your workspace organized."
        ],
        "affirmation": "I build my future with consistency."
    },
    5: {
        "focus": "Adaptability and growth",
        "suggestions": [
            "Explore a useful new skill.",
            "Maintain a healthy routine.",
            "Pause before making important decisions."
        ],
        "affirmation": "I welcome positive change."
    },
    6: {
        "focus": "Harmony and responsibility",
        "suggestions": [
            "Spend quality time with loved ones.",
            "Practice gratitude.",
            "Balance personal and professional responsibilities."
        ],
        "affirmation": "I create harmony in my life."
    },
    7: {
        "focus": "Knowledge and reflection",
        "suggestions": [
            "Spend time reading and learning.",
            "Practice meditation or quiet reflection.",
            "Maintain a personal journal."
        ],
        "affirmation": "I grow through knowledge and awareness."
    },
    8: {
        "focus": "Goals and organization",
        "suggestions": [
            "Set realistic financial goals.",
            "Review your progress weekly.",
            "Practice patience and consistency."
        ],
        "affirmation": "I work steadily towards my goals."
    },
    9: {
        "focus": "Compassion and service",
        "suggestions": [
            "Help someone without expecting a reward.",
            "Practice patience in difficult situations.",
            "Make time for meaningful community activities."
        ],
        "affirmation": "I use my strength to make a positive difference."
    }
}


def get_remedies(number):

    if number not in range(1, 10):
        raise ValueError("Number must be between 1 and 9")

    return REMEDIES[number]


# ASTROVEDA - LO SHU MISSING NUMBER REMEDIES
# Traditional numerology reference database

LOSHU_MISSING_REMEDIES = {

    1: {
        "theme": "आत्मविश्वास और अभिव्यक्ति",
        "traditional_interpretation": (
            "पारंपरिक Lo Shu मान्यता में अंक 1 "
            "अभिव्यक्ति, योजना और आत्मविश्वास से जुड़ा है।"
        ),
        "remedies": [
            "घर के उत्तर दिशा में छोटा फाउंटेन या एक्वेरियम रखे।",
            "दाहिने हाथ में लाल धागा पहनने का पारंपरिक उपाय बताया गया है।",
            "सूर्य यंत्र की पूजा एक पारंपरिक आध्यात्मिक उपाय है।"
        ]
    },

    2: {
        "theme": "धैर्य और संबंध",
        "traditional_interpretation": (
            "अंक 2 को संवेदनशीलता, धैर्य और पारिवारिक "
            "सामंजस्य से जोड़ा जाता है।"
        ),
        "remedies": [
            "दक्षिण-पश्चिम दिशा में बिना पानी वाले पर्वत का चित्र रख सकते है।",
            "मोती या क्रिस्टल की माला पहनने का पारंपरिक सुझाव मिलता है।",
            "चाँदी के गिलास में पानी पीने का पारंपरिक उपाय बताया गया है।",
            "घर में चाँदी के हंसों का जोड़ा रखने की मान्यता है।",
            "शिवलिंग पर जल अर्पित करना।",
            "चावल या चीनी का दान करना।"
        ]
    },

    3: {
        "theme": "ज्ञान और रचनात्मकता",
        "traditional_interpretation": (
            "अंक 3 को ज्ञान, शिक्षा, स्वास्थ्य और "
            "रचनात्मकता से जोड़ा जाता है।"
        ),
        "remedies": [
            "पूर्व दिशा में हरे पौधों या प्राकृतिक हरियाली का चित्र रखना।",
            "तुलसी की माला या पाँच मुखी रुद्राक्ष धारण करना।",
            "लकड़ी से बनी उपयोगी वस्तुओं का प्रयोग करना।",
            "गुरुजनों और बुजुर्गों का सम्मान करना।"
        ]
    },

    4: {
        "theme": "अनुशासन और व्यवस्था",
        "traditional_interpretation": (
            "अंक 4 को व्यावहारिकता, व्यवस्था और "
            "अनुशासन से जोड़ा जाता है।"
        ),
        "remedies": [
            "तुलसी की माला या पाँच मुखी रुद्राक्ष धारण कर सकते है।",
            "नारियल का दान करना।",
            "घर और आसपास स्वच्छता बनाए रखना।",
            "दक्षिण-पूर्व दिशा में हरे पौधों का चित्र रखना।",
            "लकड़ी से बनी उपयोगी वस्तुओं का प्रयोग करना।"
        ]
    },

    5: {
        "theme": "संचार और संतुलन",
        "traditional_interpretation": (
            "अंक 5 को संवाद, संतुलन और निर्णय क्षमता "
            "से जोड़ा जाता है।"
        ),
        "remedies": [
            "क्वार्ट्ज क्रिस्टल रखने का पारंपरिक सुझाव है।",
            "घर के मध्य भाग को साफ और व्यवस्थित रखना।",
            "मध्य भाग में बिना पानी वाले पर्वत का चित्र रखने की मान्यता है।",
            "महत्वपूर्ण निर्णयों से पहले सोच-विचार की आदत विकसित करना।"
        ]
    },

    6: {
        "theme": "परिवार और जिम्मेदारी",
        "traditional_interpretation": (
            "अंक 6 को परिवार, जिम्मेदारी, आराम और "
            "सामंजस्य से जोड़ा जाता है।"
        ),
        "remedies": [
            "महिलाओं का सम्मान और जरूरतमंदों की सहायता करना।",
            "विवाहित महिला को अपनी इच्छा और सामर्थ्य के अनुसार उपहार देना।",
            "उत्तर-पश्चिम दिशा में छह छड़ों वाली विंड चाइम रखने की मान्यता है।",
            "सोने के रंग की घड़ी या ब्रेसलेट पहनने का पारंपरिक सुझाव मिलता है।",
            "महत्वपूर्ण अवसरों पर पीले रंग के कपड़े पहनना।"
        ]
    },

    7: {
        "theme": "मानसिक शांति और आध्यात्मिकता",
        "traditional_interpretation": (
            "अंक 7 को आत्मचिंतन, मानसिक शांति और "
            "आध्यात्मिक रुचि से जोड़ा जाता है।"
        ),
        "remedies": [
            "चाँदी की चेन वाली घड़ी या ब्रेसलेट पहन सकते है।",
            "पश्चिम दिशा में सात छड़ों वाली विंड चाइम रखना।",
            "कुत्तों को भोजन और सेवा देना।",
            "सफेद, हल्के नीले या हल्के हरे रंग का प्रयोग करना।"
        ]
    },

    8: {
        "theme": "ज्ञान और निर्णय क्षमता",
        "traditional_interpretation": (
            "अंक 8 को ज्ञान, वित्तीय अनुशासन और "
            "निर्णय क्षमता से जोड़ा जाता है।"
        ),
        "remedies": [
            "उत्तर-पूर्व दिशा में क्रिस्टल रखने की पारंपरिक मान्यता है।",
            "उत्तर-पूर्व दिशा में जल से भरा कलश रखना।",
            "जरूरतमंदों को भोजन वितरित करना।",
            "वित्तीय मामलों में नियमित योजना और अनुशासन बनाए रखना।",
            "विनम्रता और सेवा भाव विकसित करना।"
        ]
    },

    9: {
        "theme": "साहस और प्रतिष्ठा",
        "traditional_interpretation": (
            "अंक 9 को साहस, पहचान, प्रतिष्ठा और "
            "मानवीय संवेदना से जोड़ा जाता है।"
        ),
        "remedies": [
            "दक्षिण दिशा में अग्नि या प्रकाश का चित्र रखने से लाभ होगा है।",
            "दक्षिण दिशा में लाल प्रकाश का प्रयोग करना।",
            "लाल धागा पहनने का पारंपरिक उपाय बताया गया है।",
            "हनुमान मंदिर में दर्शन और प्रार्थना करना।",
            "जरूरतमंदों की सहायता और सेवा करना।"
        ]
    }
}


def get_loshu_missing_remedies(missing_numbers):

    results = []

    for number in missing_numbers:

        if number in LOSHU_MISSING_REMEDIES:

            remedy_data = LOSHU_MISSING_REMEDIES[number]

            results.append({
                "number": number,
                "theme": remedy_data["theme"],
                "interpretation": remedy_data[
                    "traditional_interpretation"
                ],
                "remedies": remedy_data["remedies"]
            })

    return results

# ASTROVEDA - REPEATED NUMBER ANALYSIS

REPEATED_NUMBER_REMEDIES = {

    1: {
        "theme": "Leadership and Self Expression",
        "analysis": "Repeated 1 is traditionally associated with strong independence, initiative and self-expression.",
        "remedies": [
            "Practise listening carefully before making decisions.",
            "Offer water to the Sun as a traditional spiritual practice.",
            "Use daily reflection to balance confidence with humility."
        ]
    },

    2: {
        "theme": "Sensitivity and Relationships",
        "analysis": "Repeated 2 is traditionally associated with sensitivity, emotions and relationships.",
        "remedies": [
            "Practise meditation and emotional awareness.",
            "Offer water to Shivling as a traditional practice.",
            "Donate rice or sugar according to your capacity."
        ]
    },

    3: {
        "theme": "Knowledge and Expression",
        "analysis": "Repeated 3 is traditionally associated with learning, creativity and communication.",
        "remedies": [
            "Respect teachers and share knowledge with others.",
            "Read spiritual or educational literature regularly.",
            "Donate books or educational materials."
        ]
    },

    4: {
        "theme": "Planning and Practical Thinking",
        "analysis": "Repeated 4 is traditionally associated with organization, planning and practical thinking.",
        "remedies": [
            "Maintain an organized living and working space.",
            "Donate useful items to people in need.",
            "Develop a consistent daily routine."
        ]
    },

    5: {
        "theme": "Communication and Balance",
        "analysis": "Repeated 5 is traditionally associated with communication, adaptability and activity.",
        "remedies": [
            "Practise thoughtful communication.",
            "Spend time in nature and maintain a balanced routine.",
            "Donate green vegetables or stationery to those in need."
        ]
    },

    6: {
        "theme": "Family and Responsibility",
        "analysis": "Repeated 6 is traditionally associated with family, comfort and responsibility.",
        "remedies": [
            "Respect women and support family members.",
            "Donate clothes or useful household items.",
            "Practise balance between comfort and responsibility."
        ]
    },

    7: {
        "theme": "Reflection and Spirituality",
        "analysis": "Repeated 7 is traditionally associated with introspection and spiritual interests.",
        "remedies": [
            "Help and care for animals, especially dogs.",
            "Practise meditation and self-reflection.",
            "Donate food to people in need."
        ]
    },

    8: {
        "theme": "Discipline and Responsibility",
        "analysis": "Repeated 8 is traditionally associated with ambition, discipline and responsibility.",
        "remedies": [
            "Practise financial discipline and maintain clear records.",
            "Respect workers and people from every background.",
            "Donate food or essential supplies to those in need."
        ]
    },

    9: {
        "theme": "Courage and Recognition",
        "analysis": "Repeated 9 is traditionally associated with courage, energy and recognition.",
        "remedies": [
            "Practise patience before taking important decisions.",
            "Visit Hanuman temple if aligned with your beliefs.",
            "Participate in charitable and community service."
        ]
    }
}


def get_repeated_number_remedies(repeated_numbers):

    results = []

    for number, count in repeated_numbers.items():

        if number in REPEATED_NUMBER_REMEDIES and count > 1:

            data = REPEATED_NUMBER_REMEDIES[number]

            results.append({
                "number": number,
                "count": count,
                "theme": data["theme"],
                "analysis": data["analysis"],
                "remedies": data["remedies"]
            })

    return results


