def generate_subquestions(state):
    mission = state.mission

    # Base reasoning layer
    base_questions = [
        f"What is the core concept of {mission}?",
        f"How does {mission} work?",
        f"What are key challenges in {mission}?",
    ]

    # 🔴 If stagnation → generate deeper reasoning questions
    if state.stagnation_counter >= 2:
        deeper_questions = [
            f"What are hidden limitations of {mission}?",
            f"What advanced mechanisms drive {mission}?",
            f"What unresolved problems exist in {mission}?",
        ]
        return deeper_questions

    return base_questions
