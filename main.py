from core.state import ReasoningState
from memory.tree import KnowledgeTree
from core.controller import RecursiveController
from config import MISSION


def main():
    state = ReasoningState(MISSION)
    tree = KnowledgeTree(MISSION)

    controller = RecursiveController(state, tree)
    controller.run()


if __name__ == "__main__":
    main()
