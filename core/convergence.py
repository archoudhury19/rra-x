MAX_ITER = 7
IMPROVEMENT_THRESHOLD = 0.02
MIN_CONFIDENCE = 0.7
MIN_COVERAGE = 0.5


def check_convergence(state):
    if state.iteration_count >= MAX_ITER:
        return True

    if (
        state.improvement_delta < IMPROVEMENT_THRESHOLD
        and state.reasoning_confidence >= MIN_CONFIDENCE
        and state.coverage >= MIN_COVERAGE
    ):
        return True

    return False
