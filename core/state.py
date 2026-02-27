class ReasoningState:
    def __init__(self, mission):
        self.mission = mission

        # -----------------------------
        # Knowledge Tracking
        # -----------------------------
        self.explored_topics = set()
        self.unresolved_questions = []

        # -----------------------------
        # Core Reasoning Metrics
        # -----------------------------
        self.reasoning_confidence = 0.1
        self.reasoning_quality = 0.1
        self.global_score = 0.1

        self.improvement_delta = 1.0
        self.coverage = 0.0
        self.iteration_count = 0

        # -----------------------------
        # Refinement / Self-analysis
        # -----------------------------
        self.refinement_score = 0.0
        self.stagnation_counter = 0

        # -----------------------------
        # Best Reasoning Path
        # -----------------------------
        self.best_path_score = 0.0
        self.best_path_nodes = []

        # -----------------------------
        # History (for contradiction detection)
        # -----------------------------
        self.history = []

    # =====================================================
    # CONFIDENCE UPDATE + STAGNATION DETECTION
    # =====================================================
    def update_confidence(self, new_conf):
        self.improvement_delta = abs(new_conf - self.reasoning_confidence)

        # Detect stagnation
        if new_conf <= self.reasoning_confidence + 0.005:
            self.stagnation_counter += 1
        else:
            self.stagnation_counter = 0

        self.reasoning_confidence = round(new_conf, 3)

    # =====================================================
    # COVERAGE UPDATE
    # =====================================================
    def update_coverage(self, explored, total):
        if total > 0:
            self.coverage = round(explored / total, 3)

    # =====================================================
    # REFINEMENT SCORE (Reasoning evolution quality)
    # =====================================================
    def update_refinement(self):
        """
        Positive → reasoning improving
        Negative → reasoning degrading
        """

        if len(self.history) < 1:
            self.refinement_score = 0
            return

        prev_conf = self.history[-1]["confidence"]

        self.refinement_score = round(
            self.reasoning_confidence - prev_conf,
            3
        )

    # =====================================================
    # SAVE SNAPSHOT (for contradiction detection)
    # =====================================================
    def save_snapshot(self):
        snapshot = {
            "confidence": self.reasoning_confidence,
            "coverage": self.coverage,
            "refinement": self.refinement_score,
            "iteration": self.iteration_count,
        }

        self.history.append(snapshot)

        # Keep last 20 only (memory safe)
        if len(self.history) > 20:
            self.history.pop(0)

    # =====================================================
    # NEXT ITERATION
    # =====================================================
    def next_iteration(self):
        self.iteration_count += 1
