from ddgs import DDGS


def search_web(query, max_results=5):
    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                if "body" in r and r["body"]:
                    results.append(r["body"])
    except Exception:
        pass

    return results
