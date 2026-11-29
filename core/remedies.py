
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
