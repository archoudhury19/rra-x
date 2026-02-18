class Node:
    _counter = 0  # unique ID generator

    def __init__(self, question, depth, parent=None):
        self.id = Node._counter
        Node._counter += 1

        self.question = question
        self.summary = None
        self.evidence = []
        self.confidence = 0.0
        self.depth = depth
        self.children = []
        self.parent = parent
        self.status = "ACTIVE"


class KnowledgeTree:
    def __init__(self, root_question):
        self.root = Node(root_question, depth=0, parent=None)
        self.nodes = [self.root]

    def add_child(self, parent, question, depth):
        node = Node(question, depth, parent=parent)
        parent.children.append(node)
        self.nodes.append(node)
        return node
