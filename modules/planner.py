def generate_subquestions(state):
    mission = state.mission

    base_questions = [
        f"What is the core concept of {mission}?",
        f"How does {mission} work?",
        f"What are key challenges in {mission}?",
    ]

    return base_questions[:3]
