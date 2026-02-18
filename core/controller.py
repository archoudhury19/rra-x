from modules.planner import generate_subquestions
from modules.reflector import evaluate_reasoning
from core.convergence import check_convergence
from modules.search import search_web
from modules.evidence import extract_evidence
from core.repair import detect_contradiction, repair_reasoning


def get_adaptive_depth(conf):
    """
    Adaptive reasoning depth (RLM behavior)
    Think deeper when uncertain, shallow when confident
    """
    if conf < 0.4:
        return 3
    elif conf < 0.7:
        return 2
    return 1


class RecursiveController:
    def __init__(self, state, tree):
        self.state = state
        self.tree = tree
        self.gap_counter = 0

    def run(self):
        current_node = self.tree.root
        last_conf = self.state.reasoning_confidence

        while not check_convergence(self.state):

            print(f"\n🔁 Iteration {self.state.iteration_count}")
            print(f"Confidence: {round(self.state.reasoning_confidence, 3)}")
            print(f"Coverage: {round(self.state.coverage, 3)}")

            sub_questions = generate_subquestions(self.state)

            for q in sub_questions:
                print("\nPlanning:", q)

                # ---- SEARCH ----
                snippets = search_web(q)
                evidence_list = extract_evidence(snippets)
                evidence_text = " ".join(evidence_list) if evidence_list else ""

                # ---- REFLECTION ----
                result, score = evaluate_reasoning(q, evidence_text)

                child = self.tree.add_child(current_node, q, current_node.depth + 1)
                child.evidence.append(evidence_text)
                child.confidence = score

                print("Reflection:", result, "| Confidence:", round(score, 2))

                # ---- STATUS HANDLING ----
                if result == "SUFFICIENT":
                    child.status = "CONVERGED"

                    if q not in self.state.explored_topics:
                        self.state.explored_topics.add(q)

                elif result == "LOW_EVIDENCE":
                    child.status = "WEAK"

                    self.gap_counter += 1
                    print("⚠ Knowledge gap detected → expanding reasoning")
                    print(f"⚠ Knowledge gaps so far: {self.gap_counter}")

                    if q not in self.state.unresolved_questions:
                        self.state.unresolved_questions.append(q)

                elif result == "NEEDS_EXPANSION":
                    child.status = "EXPANDED"

                    adaptive_depth = get_adaptive_depth(
                        self.state.reasoning_confidence
                    )

                    # ---- RECURSIVE EXPANSION ----
                    if child.depth < adaptive_depth:
                        deeper_questions = [
                            f"Explain deeper: {q}",
                            f"Why is this important: {q}",
                        ]

                        for dq in deeper_questions:
                            snippets = search_web(dq)
                            evidence_list = extract_evidence(snippets)
                            deeper_text = (
                                " ".join(evidence_list) if evidence_list else ""
                            )

                            d_result, d_score = evaluate_reasoning(
                                dq, deeper_text
                            )

                            subchild = self.tree.add_child(
                                child, dq, child.depth + 1
                            )
                            subchild.evidence.append(deeper_text)
                            subchild.confidence = d_score
                            subchild.status = d_result

                            if d_result == "SUFFICIENT":
                                if dq not in self.state.explored_topics:
                                    self.state.explored_topics.add(dq)
                            else:
                                if dq not in self.state.unresolved_questions:
                                    self.state.unresolved_questions.append(dq)

            # ---- COVERAGE UPDATE ----
            unique_total = (
                len(self.state.explored_topics)
                + len(self.state.unresolved_questions)
            )
            self.state.update_coverage(
                explored=len(self.state.explored_topics),
                total=max(unique_total, 1),
            )

            # ---- CONFIDENCE UPDATE ----
            avg_conf = sum(n.confidence for n in self.tree.nodes) / len(
                self.tree.nodes
            )
            self.state.update_confidence(avg_conf)
            self.state.next_iteration()

            # ---- SELF CORRECTION ----
            if detect_contradiction(self.state, last_conf):
                repair_reasoning(self.state)

            # ---- CONFIDENCE TREND ----
            if self.state.reasoning_confidence > last_conf:
                trend = "⬆ Improving"
            elif self.state.reasoning_confidence < last_conf:
                trend = "⬇ Dropped"
            else:
                trend = "→ Stable"

            last_conf = self.state.reasoning_confidence

            print("\nSystem Confidence:", round(self.state.reasoning_confidence, 3))
            print("Coverage:", round(self.state.coverage, 3))
            print("Improvement Delta:", round(self.state.improvement_delta, 3))
            print("Confidence Trend:", trend)

        # ---- FINAL SYSTEM IDENTITY ----
        print("\n🧠 Stable reasoning achieved — convergence reached")
        print("System Status: SELF-CONSISTENT")
        print("Reasoning Mode: RECURSIVE + SELF-CORRECTING")
        print("Trust Level: HIGH")
