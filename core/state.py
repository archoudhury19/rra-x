class ReasoningState:
    def __init__(self, mission):
        self.mission = mission
        self.explored_topics = set()
        self.unresolved_questions = []

        # Core reasoning metrics
        self.reasoning_confidence = 0.1
        self.improvement_delta = 1.0
        self.iteration_count = 0
        self.coverage = 0.0

        # STEP-3 ADDITIONS
        self.history = []                 # stores past confidence snapshots
        self.stagnation_counter = 0       # detects stuck reasoning

    # ---------------------------------
    # Confidence update + stagnation detection
    # ---------------------------------
    def update_confidence(self, new_conf):
        self.improvement_delta = abs(new_conf - self.reasoning_confidence)
        self.reasoning_confidence = new_conf

        # Detect stagnation (very small improvement)
        if self.improvement_delta < 0.05:
            self.stagnation_counter += 1
        else:
            self.stagnation_counter = 0

    # ---------------------------------
    def update_coverage(self, explored, total):
        if total > 0:
            self.coverage = explored / total

    # ---------------------------------
    def save_snapshot(self):
        """Save reasoning snapshot for contradiction detection"""
        self.history.append({
            "confidence": self.reasoning_confidence,
            "coverage": self.coverage,
            "iteration": self.iteration_count,
        })

        # keep last 10 only
        if len(self.history) > 10:
            self.history.pop(0)

    # ---------------------------------
    def next_iteration(self):
        self.iteration_count += 1
