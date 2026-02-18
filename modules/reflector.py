def evaluate_reasoning(question, evidence):

    if not evidence or len(evidence) < 60:
        return "LOW_EVIDENCE", 0.4

    length_score = min(len(evidence) / 600, 1.0)

    if length_score > 0.75:
        return "SUFFICIENT", 0.85 + (0.1 * length_score)
    elif length_score > 0.45:
        return "NEEDS_EXPANSION", 0.65 + (0.1 * length_score)
    else:
        return "LOW_EVIDENCE", 0.45
