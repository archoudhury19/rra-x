MAX_ITER = 6
IMPROVEMENT_THRESHOLD = 0.03
MIN_CONFIDENCE = 0.65


def check_convergence(state):
    if state.iteration_count >= MAX_ITER:
        return True

    if (
        state.improvement_delta < IMPROVEMENT_THRESHOLD
        and state.reasoning_confidence >= MIN_CONFIDENCE
    ):
        return True

    return False
