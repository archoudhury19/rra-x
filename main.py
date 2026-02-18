from core.state import ReasoningState
from memory.tree import KnowledgeTree
from core.controller import RecursiveController
from config import MISSION
from core.report import generate_report
from visualize.tree_viz import visualize_tree
from core.verify import verify_conclusion   # <-- ADD THIS


def main():
    state = ReasoningState(MISSION)
    tree = KnowledgeTree(MISSION)

    controller = RecursiveController(state, tree)
    controller.run()

    # ---- FINAL REPORT ----
    generate_report(state, tree)

    # ---- VISUALIZATION ----
    visualize_tree(tree)

    # ---- SELF VERIFICATION ----
    verify_conclusion(state)   # <-- ADD THIS


if __name__ == "__main__":
    main()
