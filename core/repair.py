# --------------------------------------------
# CONTRADICTION DETECTION
# --------------------------------------------

def detect_contradiction(state, last_conf):
    """
    Detect meaningful instability in reasoning.
    Triggers when reasoning worsens or refinement negative.
    """

    # Need at least 2 snapshots to compare
    if len(state.history) < 2:
        return False

    prev = state.history[-2]
    curr = state.history[-1]

    # ---- CONDITIONS ----
    confidence_drop = curr["confidence"] < prev["confidence"] - 0.03
    negative_refinement = curr["refinement"] < 0
    coverage_drop = curr["coverage"] < prev["coverage"] - 0.03

    if confidence_drop or negative_refinement or coverage_drop:
        return True

    return False


# --------------------------------------------
# REPAIR MECHANISM
# --------------------------------------------

def repair_reasoning(state):
    print("\n⚠ CONTRADICTION DETECTED — Repairing reasoning...")

    # Reduce confidence slightly (simulate uncertainty)
    state.reasoning_confidence *= 0.92

    # Remove excessive unresolved spikes (stabilize reasoning)
    if len(state.unresolved_questions) > 2:
        state.unresolved_questions = state.unresolved_questions[:2]

    # Slight dampening to avoid oscillation
    state.improvement_delta *= 0.7

    print("🛠 Repair complete — reasoning stabilized\n")
