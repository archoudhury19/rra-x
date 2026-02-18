def generate_subquestions(state):
    mission = state.mission

    # ---------- PRIORITY: unresolved reasoning ----------
    if state.unresolved_questions:
        base_questions = list(dict.fromkeys(state.unresolved_questions))
    else:
        base_questions = [
            f"What is the core concept of {mission}?",
            f"How does {mission} work?",
            f"What are key challenges in {mission}?",
        ]

    # ---------- REMOVE already solved ----------
    filtered = [
        q for q in base_questions
        if q not in state.explored_topics
    ]

    # If everything solved, allow small re-check (optional)
    if not filtered:
        return []

    return filtered[:3]
