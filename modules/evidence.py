def extract_evidence(snippets):
    clean = []

    for s in snippets:
        if s and len(s) > 120:
            clean.append(s.strip())

    return clean[:4]
