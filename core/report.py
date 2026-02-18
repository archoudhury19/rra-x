def generate_report(state, tree):
    print("\n========== FINAL REPORT ==========")

    print("\nMission:", state.mission)
    print("Final Confidence:", round(state.reasoning_confidence, 3))
    print("Coverage:", round(state.coverage, 3))

    print("\nExplored Topics:")
    for t in state.explored_topics:
        print("-", t)

    if state.unresolved_questions:
        print("\nKnowledge Gaps:")
        for q in state.unresolved_questions:
            print("-", q)

    print("\nTotal Nodes:", len(tree.nodes))
    print("==================================\n")
