def compute_global_score(state, tree):
    """
    True intelligence score of system
    Not just confidence — includes structure + reasoning strength
    """

    avg_conf = sum(n.confidence for n in tree.nodes) / len(tree.nodes)

    depth_bonus = max(n.depth for n in tree.nodes) / 5
    exploration_bonus = len(state.explored_topics) / (len(tree.nodes) + 1)

    quality = (avg_conf * 0.6) + (depth_bonus * 0.2) + (exploration_bonus * 0.2)

    state.reasoning_quality = round(quality, 3)

    # GLOBAL INTELLIGENCE
    state.global_score = round(
        (state.reasoning_confidence * 0.5) +
        (state.reasoning_quality * 0.5),
        3
    )
