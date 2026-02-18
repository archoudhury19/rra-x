from modules.search import search_web
from modules.evidence import extract_evidence
from modules.reflector import evaluate_reasoning


def verify_conclusion(state):
    print("\n🔍 Self-Verification Phase — Rechecking reasoning")

    weak_areas = []
    strong_areas = []

    for topic in state.explored_topics:
        print("\nChecking:", topic)

        snippets = search_web(topic)
        evidence_list = extract_evidence(snippets)
        evidence_text = " ".join(evidence_list) if evidence_list else ""

        result, score = evaluate_reasoning(topic, evidence_text)

        if result == "LOW_EVIDENCE":
            print("⚠ Weak support detected")
            weak_areas.append(topic)
        else:
            print("✅ Reasoning consistent")
            strong_areas.append(topic)

    print("\n========== VERIFICATION RESULT ==========")

    if not weak_areas:
        print("✅ All major conclusions verified successfully")
        print("System reasoning is stable and well-supported.")
    else:
        print("⚠ Some areas have weak evidence:")
        for w in weak_areas:
            print("-", w)

        print("\nSystem confidence should be treated cautiously.")

    print("=========================================\n")
