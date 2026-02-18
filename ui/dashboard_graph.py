import networkx as nx
import plotly.graph_objects as go


# ---------- COLOR BY CONFIDENCE ----------
def confidence_color(conf, status):
    if status == "WEAK":
        return "red"

    if conf < 0.4:
        return "#ff4d4d"
    elif conf < 0.7:
        return "#ffa500"
    elif conf < 0.85:
        return "#ffd700"
    else:
        return "#32cd32"


# ---------- BUILD GRAPH ----------
def build_graph(tree):
    G = nx.DiGraph()

    # --- Add nodes ---
    for idx, node in enumerate(tree.nodes):
        G.add_node(
            idx,
            label=node.question[:60],
            confidence=node.confidence,
            status=node.status,
            depth=node.depth,
        )

        if hasattr(node, "parent") and node.parent is not None:
            parent_index = tree.nodes.index(node.parent)
            G.add_edge(parent_index, idx)

    # --- Layout (organic force layout) ---
    pos = nx.spring_layout(G, k=0.6, iterations=50)

    # ---- EDGES ----
    edge_x, edge_y = [], []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x += [x0, x1, None]
        edge_y += [y0, y1, None]

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        line=dict(width=1, color="#888"),
        hoverinfo="none",
        mode="lines",
    )

    # ---- NODES ----
    node_x, node_y, colors, texts = [], [], [], []

    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)

        conf = G.nodes[node]["confidence"]
        status = G.nodes[node]["status"]

        colors.append(confidence_color(conf, status))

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
        marker=dict(size=20, color=colors, line_width=2),
        text=texts,
    )

    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20),
        height=650,
        plot_bgcolor="black",
        paper_bgcolor="black",
        font=dict(color="white"),
    )

    return fig
