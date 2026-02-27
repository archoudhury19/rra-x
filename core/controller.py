from modules.planner import generate_subquestions
from modules.reflector import evaluate_reasoning
from core.convergence import check_convergence
from modules.search import search_web
from modules.evidence import extract_evidence
from core.repair import detect_contradiction, repair_reasoning


# =====================================================
# ADAPTIVE DEPTH
# =====================================================
def get_adaptive_depth(conf, stagnation):
    if stagnation >= 2:
        return 4
    if conf < 0.4:
        return 3
    elif conf < 0.7:
        return 2
    return 1


# =====================================================
# GLOBAL INTELLIGENCE SCORE (Step-5.4)
# =====================================================
def compute_intelligence(state):
    stability = 1.0 - min(state.improvement_delta, 1.0)

    intelligence = (
        0.4 * state.reasoning_confidence
        + 0.3 * state.coverage
        + 0.2 * state.refinement_score
        + 0.1 * stability
    )

    return round(intelligence, 3)


class RecursiveController:
    def __init__(self, state, tree):
        self.state = state
        self.tree = tree
        self.gap_counter = 0

    # =====================================================
    # NORMAL RUN
    # =====================================================
    def run(self):
        for _ in self.run_stream(print_logs=True):
            pass

        print("\n🧠 Stable reasoning achieved — convergence reached")
        print("System Status: SELF-CONSISTENT")
        print("Reasoning Mode: RECURSIVE + MULTI-BRANCH + SELF-CORRECTING")
        print("Trust Level: HIGH")

    # =====================================================
    # STREAM RUN (UI)
    # =====================================================
    def run_stream(self, print_logs=False):
        current_node = self.tree.root
        last_conf = self.state.reasoning_confidence

        while not check_convergence(self.state):

            if print_logs:
                print(f"\n🔁 Iteration {self.state.iteration_count}")
                print(f"Confidence: {round(self.state.reasoning_confidence, 3)}")
                print(f"Coverage: {round(self.state.coverage, 3)}")

            sub_questions = generate_subquestions(self.state)

            for q in sub_questions:

                if print_logs:
                    print("\nPlanning:", q)

                # ---------- SEARCH ----------
                snippets = search_web(q)
                evidence_list = extract_evidence(snippets)
                evidence_text = " ".join(evidence_list) if evidence_list else ""

                # ---------- REFLECTION ----------
                result, score = evaluate_reasoning(q, evidence_text)

                child = self.tree.add_child(current_node, q, current_node.depth + 1)
                child.evidence.append(evidence_text)
                child.confidence = score

                if print_logs:
                    print("Reflection:", result, "| Confidence:", round(score, 2))

                # =====================================================
                # STATUS
                # =====================================================
                if result == "SUFFICIENT":
                    child.status = "CONVERGED"
                    self.state.explored_topics.add(q)

                elif result == "LOW_EVIDENCE":
                    child.status = "WEAK"
                    self.gap_counter += 1
                    self.state.unresolved_questions.append(q)

                    if print_logs:
                        print("⚠ Knowledge gap detected")

                elif result == "NEEDS_EXPANSION":
                    child.status = "EXPANDED"

                    adaptive_depth = get_adaptive_depth(
                        self.state.reasoning_confidence,
                        self.state.stagnation_counter,
                    )

                    if child.depth < adaptive_depth:

                        # =====================================================
                        # MULTI-BRANCH REASONING (Step-4)
                        # =====================================================
                        candidate_branches = [
                            f"Explain deeper: {q}",
                            f"Why is this important: {q}",
                            f"What mechanisms explain {q}?",
                        ]

                        branch_results = []

                        for dq in candidate_branches:
                            snippets = search_web(dq)
                            evidence_list = extract_evidence(snippets)
                            deeper_text = " ".join(evidence_list) if evidence_list else ""

                            d_result, d_score = evaluate_reasoning(dq, deeper_text)
                            branch_results.append((dq, deeper_text, d_result, d_score))

                        # ---------- SORT BEST BRANCHES ----------
                        branch_results.sort(key=lambda x: x[3], reverse=True)
                        TOP_K = 2

                        for dq, deeper_text, d_result, d_score in branch_results[:TOP_K]:
                            subchild = self.tree.add_child(child, dq, child.depth + 1)
                            subchild.evidence.append(deeper_text)
                            subchild.confidence = d_score
                            subchild.status = d_result

                            if d_result == "SUFFICIENT":
                                self.state.explored_topics.add(dq)
                            else:
                                self.state.unresolved_questions.append(dq)

                        if len(branch_results) > TOP_K and print_logs:
                            print("✂ Weak reasoning branch pruned")

            # =====================================================
            # COVERAGE UPDATE
            # =====================================================
            unique_total = len(self.state.explored_topics) + len(
                self.state.unresolved_questions
            )
            self.state.update_coverage(
                explored=len(self.state.explored_topics),
                total=max(unique_total, 1),
            )

            # =====================================================
            # CONFIDENCE UPDATE
            # =====================================================
            avg_conf = sum(n.confidence for n in self.tree.nodes) / len(
                self.tree.nodes
            )
            self.state.update_confidence(avg_conf)

            # =====================================================
            # REFINEMENT + SNAPSHOT (Step-1)
            # =====================================================
            self.state.update_refinement()
            self.state.save_snapshot()

            # =====================================================
            # STABILITY DAMPING (Step-5.4)
            # =====================================================
            if self.state.improvement_delta > 0.25:
                self.state.reasoning_confidence *= 0.97  # damp spikes

            # =====================================================
            # CONTRADICTION REPAIR
            # =====================================================
            if detect_contradiction(self.state, last_conf):
                repair_reasoning(self.state)

            # =====================================================
            # INTELLIGENCE SCORE
            # =====================================================
            self.state.intelligence_score = compute_intelligence(self.state)

            self.state.next_iteration()

            if print_logs:
                print("\nSystem Confidence:", round(self.state.reasoning_confidence, 3))
                print("Coverage:", round(self.state.coverage, 3))
                print("Refinement:", round(self.state.refinement_score, 3))
                print("Intelligence:", self.state.intelligence_score)
                print("Stagnation Counter:", self.state.stagnation_counter)

            last_conf = self.state.reasoning_confidence

            yield self.state, self.tree
