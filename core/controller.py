from modules.planner import generate_subquestions
from modules.reflector import evaluate_reasoning
from core.convergence import check_convergence
from modules.search import search_web
from modules.evidence import extract_evidence
from core.repair import detect_contradiction, repair_reasoning


# =====================================================
# ADAPTIVE DEPTH (Step-3)
# =====================================================
def get_adaptive_depth(conf, stagnation):
    if stagnation >= 2:
        return 4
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

    # =====================================================
    # NORMAL RUN
    # =====================================================
    def run(self):
        for _ in self.run_stream(print_logs=True):
            pass

        print("\n🧠 Stable reasoning achieved — convergence reached")
        print("System Status: SELF-CONSISTENT")
        print("Reasoning Mode: RECURSIVE + MULTI-BRANCH SEARCH")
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
                        self.state.stagnation_counter
                    )

                    if child.depth < adaptive_depth:

                        # =====================================================
                        # STEP-4 MULTI-BRANCH REASONING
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

                        # ---------- SORT BRANCHES BY SCORE ----------
                        branch_results.sort(key=lambda x: x[3], reverse=True)

                        TOP_K = 2  # keep best reasoning paths

                        for dq, deeper_text, d_result, d_score in branch_results[:TOP_K]:

                            subchild = self.tree.add_child(child, dq, child.depth + 1)
                            subchild.evidence.append(deeper_text)
                            subchild.confidence = d_score
                            subchild.status = d_result

                            if d_result == "SUFFICIENT":
                                self.state.explored_topics.add(dq)
                            else:
                                self.state.unresolved_questions.append(dq)

                        # ---------- PRUNE WEAK BRANCH ----------
                        if len(branch_results) > TOP_K and print_logs:
                            print("✂ Weak reasoning branch pruned")

            # =====================================================
            # COVERAGE
            # =====================================================
            unique_total = len(self.state.explored_topics) + len(self.state.unresolved_questions)
            self.state.update_coverage(
                explored=len(self.state.explored_topics),
                total=max(unique_total, 1),
            )

            # =====================================================
            # CONFIDENCE
            # =====================================================
            avg_conf = sum(n.confidence for n in self.tree.nodes) / len(self.tree.nodes)
            self.state.update_confidence(avg_conf)

            if self.state.stagnation_counter >= 2 and print_logs:
                print("🧠 Reasoning stagnation detected → forcing deeper recursive thinking")

            # =====================================================
            # SELF-CORRECTION
            # =====================================================
            if detect_contradiction(self.state, last_conf):
                repair_reasoning(self.state)

            self.state.next_iteration()

            if print_logs:
                print("\nSystem Confidence:", round(self.state.reasoning_confidence, 3))
                print("Coverage:", round(self.state.coverage, 3))
                print("Improvement Delta:", round(self.state.improvement_delta, 3))
                print("Stagnation Counter:", self.state.stagnation_counter)

            last_conf = self.state.reasoning_confidence

            yield self.state, self.tree
