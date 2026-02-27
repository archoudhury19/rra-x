def find_best_path(tree, state):
    """
    Find strongest reasoning chain from root → leaf
    """

    best_score = 0
    best_path = []

    def dfs(node, path, score_sum, depth):
        nonlocal best_score, best_path

        new_score = score_sum + node.confidence
        new_path = path + [node]

        if not node.children:
            avg_score = new_score / (depth + 1)
            if avg_score > best_score:
                best_score = avg_score
                best_path = new_path

        for child in node.children:
            dfs(child, new_path, new_score, depth + 1)

    dfs(tree.root, [], 0, 0)

    state.best_path_score = round(best_score, 3)
    state.best_path_nodes = best_path
