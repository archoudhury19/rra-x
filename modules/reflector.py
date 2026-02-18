import random

def evaluate_reasoning(question, evidence):
    # TEMP simulated evaluation
    score = random.uniform(0.4, 0.9)

    if score > 0.75:
        return "SUFFICIENT", score
    elif score > 0.55:
        return "NEEDS_EXPANSION", score
    else:
        return "LOW_EVIDENCE", score
