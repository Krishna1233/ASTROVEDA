
MULANK_MEANINGS = {
    1: "Leadership, independence and initiative.",
    2: "Cooperation, sensitivity and diplomacy.",
    3: "Creativity, communication and expression.",
    4: "Discipline, planning and practical thinking.",
    5: "Adaptability, curiosity and freedom.",
    6: "Responsibility, harmony and relationships.",
    7: "Research, reflection and spiritual curiosity.",
    8: "Ambition, management and persistence.",
    9: "Compassion, courage and humanitarian thinking."
}

BHAGYANK_MEANINGS = {
    1: "A path associated with initiative and self-confidence.",
    2: "A path associated with partnership and patience.",
    3: "A path associated with learning and creativity.",
    4: "A path associated with structure and consistency.",
    5: "A path associated with change and exploration.",
    6: "A path associated with care and responsibility.",
    7: "A path associated with knowledge and introspection.",
    8: "A path associated with goals and organization.",
    9: "A path associated with service and compassion."
}


def generate_personal_analysis(mulank, bhagyank):

    if mulank not in range(1, 10):
        raise ValueError("Invalid Mulank")

    if bhagyank not in range(1, 10):
        raise ValueError("Invalid Bhagyank")

    return {
        "mulank": mulank,
        "bhagyank": bhagyank,
        "personality": MULANK_MEANINGS[mulank],
        "life_path": BHAGYANK_MEANINGS[bhagyank],
        "combined_insight": (
            f"Your Mulank is {mulank} and Bhagyank is {bhagyank}. "
            "Explore how these two number themes may complement "
            "each other in your personal journey."
        )
    }

