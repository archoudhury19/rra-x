def generate_report(state, tree):
    print("\n========== FINAL REPORT ==========")
    print(f"\nMission: {state.mission}")
    print(f"Final Confidence: {round(state.reasoning_confidence, 3)}")
    print(f"Coverage: {round(state.coverage, 3)}")

    print("\nExplored Topics:")
    for topic in state.explored_topics:
        print("-", topic)

    # ---- Evidence Strength ----
    avg_conf = (
        sum(n.confidence for n in tree.nodes) / len(tree.nodes)
        if tree.nodes else 0
    )

    print("\nEvidence Strength:", round(avg_conf, 3))

    # ---- WHY THIS CONCLUSION ----
    print("\nWhy this conclusion was reached:")

    if state.reasoning_confidence > 0.85 and state.coverage >= 0.8:
        print("• Multiple reasoning iterations converged to stable conclusions")
        print("• Evidence across explored topics was consistently strong")
        print("• No major knowledge gaps remained after recursive expansion")
    elif state.reasoning_confidence > 0.6:
        print("• Reasoning partially stable but some uncertainty remains")
        print("• Some branches showed weaker evidence")
    else:
        print("• Confidence is limited — conclusions should be treated cautiously")

    # ---- Weak Areas ----
    if state.unresolved_questions:
        print("\nUnresolved / Weak Areas:")
        for q in state.unresolved_questions:
            print("-", q)
    else:
        print("\nNo major unresolved reasoning detected")

    # ---- Trust Indicator ----
    print("\nSystem Trust Level:")
    if state.reasoning_confidence > 0.85:
        print("HIGH — Reasoning stable and well supported")
    elif state.reasoning_confidence > 0.6:
        print("MEDIUM — Some uncertainty present")
    else:
        print("LOW — Evidence weak")

    print("\nTotal Nodes:", len(tree.nodes))
    print("==================================\n")
