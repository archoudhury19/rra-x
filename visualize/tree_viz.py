import networkx as nx
import matplotlib.pyplot as plt


def get_color(node):
    if node.status == "CONVERGED":
        return "#2ecc71"   # green
    elif node.status == "WEAK":
        return "#e74c3c"   # red
    elif node.status == "EXPANDED":
        return "#f39c12"   # orange
    return "#3498db"       # blue (default)


def visualize_tree(tree):
    G = nx.DiGraph()

    node_map = {}
    colors = []

    for idx, node in enumerate(tree.nodes):
        short_q = node.question[:32] + "..." if len(node.question) > 32 else node.question
        label = f"{short_q}\nConf:{round(node.confidence,2)}"

        G.add_node(idx, label=label)
        node_map[id(node)] = idx
        colors.append(get_color(node))

    for parent in tree.nodes:
        for child in parent.children:
            G.add_edge(node_map[id(parent)], node_map[id(child)])

    pos = nx.spring_layout(G, seed=42)
    labels = nx.get_node_attributes(G, "label")

    plt.figure(figsize=(12, 9))
    nx.draw(
        G,
        pos,
        with_labels=False,
        node_color=colors,
        node_size=2600,
        edge_color="#555",
        width=1.2,
    )
    nx.draw_networkx_labels(G, pos, labels, font_size=8)

    plt.title("RRA-X Recursive Reasoning Tree", fontsize=14)
    plt.show()
