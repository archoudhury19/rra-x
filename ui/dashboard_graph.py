import networkx as nx
import plotly.graph_objects as go


# =====================================================
# COLOR BY CONFIDENCE
# =====================================================
def confidence_color(conf, status):
    if status == "WEAK":
        return "#ff2e2e"

    if conf < 0.4:
        return "#ff4d4d"
    elif conf < 0.7:
        return "#ffa500"
    elif conf < 0.85:
        return "#ffd700"
    else:
        return "#32cd32"


# =====================================================
# STRONGEST REASONING PATH (DFS MAX CONFIDENCE SUM)
# =====================================================
def get_strongest_path(tree):
    best_path = []
    best_score = -1

    def dfs(node, path, score):
        nonlocal best_path, best_score

        new_score = score + node.confidence
        new_path = path + [node]

        if not node.children:
            if new_score > best_score:
                best_score = new_score
                best_path = new_path
            return

        for child in node.children:
            dfs(child, new_path, new_score)

    dfs(tree.root, [], 0)

    index_map = {n: i for i, n in enumerate(tree.nodes)}
    return [index_map[n] for n in best_path]


# =====================================================
# CLEAN CENTERED TREE LAYOUT (NO DRIFT / NO FAN)
# =====================================================
def tree_layout(G):
    pos = {}
    levels = {}

    # Group by depth
    for node in G.nodes():
        depth = G.nodes[node]["depth"]
        levels.setdefault(depth, []).append(node)

    y_gap = 2.2
    x_gap = 2.6

    for depth, nodes in levels.items():
        count = len(nodes)

        # Center nodes horizontally
        for i, node in enumerate(nodes):
            x = (i - (count - 1) / 2) * x_gap
            y = -depth * y_gap
            pos[node] = (x, y)

    return pos


# =====================================================
# BUILD GRAPH
# =====================================================
def build_graph(tree):
    G = nx.DiGraph()

    # ---------- ADD NODES ----------
    for idx, node in enumerate(tree.nodes):
        G.add_node(
            idx,
            label=node.question[:60],
            confidence=node.confidence,
            status=node.status,
            depth=node.depth,
        )

        if node.parent is not None:
            parent_index = tree.nodes.index(node.parent)
            G.add_edge(parent_index, idx)

    # ---------- STRONGEST PATH ----------
    strongest_nodes = set(get_strongest_path(tree))

    # ---------- LAYOUT ----------
    pos = tree_layout(G)

    # =====================================================
    # EDGES
    # =====================================================
    edge_x, edge_y, edge_colors, edge_widths = [], [], [], []

    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]

        edge_x += [x0, x1, None]
        edge_y += [y0, y1, None]

        # Highlight strongest path edges
        if edge[0] in strongest_nodes and edge[1] in strongest_nodes:
            edge_colors.append("#00ffff")
            edge_widths.append(2.5)
        else:
            edge_colors.append("#444")
            edge_widths.append(1)

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        hoverinfo="none",
        line=dict(color="#666", width=1.2),
    )

    # =====================================================
    # NODES
    # =====================================================
    node_x, node_y, colors, sizes, texts, opacities = [], [], [], [], [], []

    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)

        conf = G.nodes[node]["confidence"]
        status = G.nodes[node]["status"]

        # ---------- STRONGEST PATH GLOW ----------
        if node in strongest_nodes:
            colors.append("#00ffff")
            sizes.append(30)
            opacities.append(1.0)

        # ---------- WEAK FADE ----------
        elif status == "WEAK":
            colors.append("#ff2e2e")
            sizes.append(18)
            opacities.append(0.5)

        else:
            colors.append(confidence_color(conf, status))
            sizes.append(20)
            opacities.append(0.9)

        texts.append(
            f"<b>{G.nodes[node]['label']}</b>"
            f"<br>Confidence: {round(conf,2)}"
            f"<br>Status: {status}"
            f"<br>Depth: {G.nodes[node]['depth']}"
        )

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers",
        hoverinfo="text",
        text=texts,
        marker=dict(
            size=sizes,
            color=colors,
            opacity=opacities,
            line=dict(width=1.5, color="#111"),
        ),
    )

    # =====================================================
    # FIGURE
    # =====================================================
    fig = go.Figure(data=[edge_trace, node_trace])

    fig.update_layout(
        showlegend=False,
        margin=dict(l=10, r=10, t=10, b=10),
        height=720,
        plot_bgcolor="black",
        paper_bgcolor="black",
        font=dict(color="white"),
        xaxis=dict(showgrid=False, zeroline=False, visible=False),
        yaxis=dict(showgrid=False, zeroline=False, visible=False),
    )

    return fig
