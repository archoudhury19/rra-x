from modules.planner import generate_subquestions
from modules.reflector import evaluate_reasoning
from core.convergence import check_convergence


class RecursiveController:
    def __init__(self, state, tree):
        self.state = state
        self.tree = tree

    def run(self):
        current_node = self.tree.root

        while not check_convergence(self.state):
            print(f"\n--- Iteration {self.state.iteration_count} ---")

            sub_questions = generate_subquestions(self.state)

            for q in sub_questions:
                print("Planning:", q)

                # Simulated evidence
                evidence = f"Evidence about {q}"

                result, score = evaluate_reasoning(q, evidence)

                child = self.tree.add_child(current_node, q, current_node.depth + 1)
                child.evidence.append(evidence)
                child.confidence = score

                print("Reflection:", result, "| Confidence:", round(score, 2))

                if result == "SUFFICIENT":
                    child.status = "CONVERGED"
                elif result == "LOW_EVIDENCE":
                    child.status = "WEAK"
                else:
                    child.status = "EXPANDED"

            # Simulated confidence update
            avg_conf = sum(n.confidence for n in self.tree.nodes) / len(self.tree.nodes)
            self.state.update_confidence(avg_conf)
            self.state.next_iteration()

            print("System Confidence:", round(self.state.reasoning_confidence, 3))
            print("Improvement Delta:", round(self.state.improvement_delta, 3))

        print("\n=== CONVERGED ===")
