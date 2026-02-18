class Node:
    def __init__(self, question, depth):
        self.question = question
        self.summary = None
        self.evidence = []
        self.confidence = 0.0
        self.depth = depth
        self.children = []
        self.status = "ACTIVE"


class KnowledgeTree:
    def __init__(self, root_question):
        self.root = Node(root_question, depth=0)
        self.nodes = [self.root]

    def add_child(self, parent, question, depth):
        node = Node(question, depth)
        parent.children.append(node)
        self.nodes.append(node)
        return node
