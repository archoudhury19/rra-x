class ReasoningState:
    def __init__(self, mission):
        self.mission = mission
        self.explored_topics = set()
        self.unresolved_questions = []
        self.evidence_strength = 0.0
        self.reasoning_confidence = 0.1
        self.improvement_delta = 1.0
        self.iteration_count = 0
        self.coverage = 0.0
        self.total_questions = 0

    def update_confidence(self, new_conf):
        self.improvement_delta = abs(new_conf - self.reasoning_confidence)
        self.reasoning_confidence = new_conf

    def update_coverage(self, explored, total):
        if total > 0:
            self.coverage = explored / total

    def next_iteration(self):
        self.iteration_count += 1
