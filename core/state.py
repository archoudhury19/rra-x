class ReasoningState:
    def __init__(self, mission):
        self.mission = mission

        self.explored_topics = set()
        self.unresolved_questions = []

        self.reasoning_confidence = 0.1
        self.improvement_delta = 1.0
        self.iteration_count = 0
        self.coverage = 0.0

        # ---------- NEW (Step-1 Recursive Refinement) ----------
        self.history = []                 # store per-iteration snapshots
        self.refinement_score = 0.0       # improvement indicator
        self.last_explored_count = 0
        self.last_unresolved_count = 0

    # ---------------- Confidence ----------------
    def update_confidence(self, new_conf):
        self.improvement_delta = abs(new_conf - self.reasoning_confidence)
        self.reasoning_confidence = new_conf

    # ---------------- Coverage ----------------
    def update_coverage(self, explored, total):
        if total > 0:
            self.coverage = explored / total

    # ---------------- Refinement Tracking (NEW) ----------------
    def update_refinement(self):
        explored_now = len(self.explored_topics)
        unresolved_now = len(self.unresolved_questions)

        improvement = (explored_now - self.last_explored_count) - (
            unresolved_now - self.last_unresolved_count
        )

        self.refinement_score = improvement

        self.last_explored_count = explored_now
        self.last_unresolved_count = unresolved_now

    # ---------------- Save Iteration Snapshot (NEW) ----------------
    def save_snapshot(self):
        self.history.append({
            "iteration": self.iteration_count,
            "confidence": round(self.reasoning_confidence, 3),
            "coverage": round(self.coverage, 3),
            "explored": len(self.explored_topics),
            "unresolved": len(self.unresolved_questions),
            "refinement": self.refinement_score,
        })

    # ---------------- Iteration ----------------
    def next_iteration(self):
        self.iteration_count += 1
