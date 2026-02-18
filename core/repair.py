def detect_contradiction(state, last_conf):
    # Detect meaningful drop in reasoning quality
    if state.reasoning_confidence < last_conf - 0.03:
        return True
    return False


def repair_reasoning(state):
    print("\n⚠ Contradiction detected — re-evaluating reasoning...")

    # Boost slightly (simulate deeper reasoning recovery)
    state.reasoning_confidence = min(1.0, state.reasoning_confidence + 0.06)

    print("Repair successful — reasoning stabilized")
