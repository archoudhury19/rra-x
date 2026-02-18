MAX_ITER = 10
IMPROVEMENT_THRESHOLD = 0.01
MIN_CONFIDENCE = 0.75
MIN_COVERAGE = 0.6
MIN_ITER_BEFORE_STOP = 4


def check_convergence(state):

    # --- Allow system to run enough for stagnation detection ---
    if state.iteration_count < MIN_ITER_BEFORE_STOP:
        return False

    # --- Hard stop ---
    if state.iteration_count >= MAX_ITER:
        return True

    # --- True convergence ---
    if (
        state.improvement_delta < IMPROVEMENT_THRESHOLD
        and state.reasoning_confidence >= MIN_CONFIDENCE
        and state.coverage >= MIN_COVERAGE
        and state.stagnation_counter >= 2   # 🔴 Required for Step-3
    ):
        return True

    return False
