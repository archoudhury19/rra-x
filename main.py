from core.state import ReasoningState
from memory.tree import KnowledgeTree
from core.controller import RecursiveController
from config import MISSION
from core.report import generate_report
from core.verify import verify_conclusion
from ui.dashboard import run_dashboard


def main():
    state = ReasoningState(MISSION)
    tree = KnowledgeTree(MISSION)

    controller = RecursiveController(state, tree)

    # STREAM reasoning into dashboard
    run_dashboard(controller, state, tree)

    # Final report after convergence
    generate_report(state, tree)
    verify_conclusion(state)


if __name__ == "__main__":
    main()
