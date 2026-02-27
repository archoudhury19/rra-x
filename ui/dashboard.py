import streamlit as st
import time
from collections import deque
from ui.dashboard_graph import build_graph


# =====================================================
# INTELLIGENCE SCORE
# =====================================================
def compute_intelligence(state):
    stability = 1.0 - min(state.improvement_delta * 5, 1.0)

    intelligence = (
        0.40 * state.reasoning_confidence
        + 0.25 * state.coverage
        + 0.20 * getattr(state, "refinement_score", 0)
        + 0.15 * stability
    )

    return round(intelligence, 3), round(stability, 3)


# =====================================================
# TREND DETECTOR
# =====================================================
def get_trend(curr, prev):
    if prev is None:
        return "→"

    if curr > prev + 0.002:
        return "⬆"
    elif curr < prev - 0.002:
        return "⬇"
    return "→"


# =====================================================
# REASONING MODE DETECTOR
# =====================================================
def detect_mode(state):
    if state.iteration_count < 2:
        return "Exploration"

    if getattr(state, "stagnation_counter", 0) >= 2:
        return "Deep Reasoning"

    if state.improvement_delta < 0.01:
        return "Converging"

    return "Adaptive"


# =====================================================
# DASHBOARD
# =====================================================
def run_dashboard(controller, state, tree):

    st.set_page_config(layout="wide")
    st.title("🧠 RRA-X — Recursive Reasoning Engine")

    # ---------- HISTORY TRACKERS ----------
    confidence_history = deque(maxlen=30)
    prev_conf = None

    # ---------- LAYOUT ----------
    col_graph, col_brain = st.columns([2.3, 1])

    graph_placeholder = col_graph.empty()
    metrics_placeholder = col_brain.empty()
    intel_placeholder = col_brain.empty()
    spark_placeholder = col_brain.empty()

    # =====================================================
    # STREAM LOOP
    # =====================================================
    for updated_state, updated_tree in controller.run_stream():

        intelligence, stability = compute_intelligence(updated_state)

        confidence_history.append(updated_state.reasoning_confidence)
        trend = get_trend(updated_state.reasoning_confidence, prev_conf)
        mode = detect_mode(updated_state)

        # =====================================================
        # METRICS PANEL
        # =====================================================
        with metrics_placeholder.container():

            st.markdown("### System Metrics")

            c1, c2 = st.columns(2)
            c1.metric("Confidence", round(updated_state.reasoning_confidence, 3), trend)
            c2.metric("Coverage", round(updated_state.coverage, 3))

            c3, c4 = st.columns(2)
            c3.metric("Iteration", updated_state.iteration_count)
            c4.metric("Knowledge Gaps", len(updated_state.unresolved_questions))

        # =====================================================
        # INTELLIGENCE PANEL
        # =====================================================
        with intel_placeholder.container():

            st.markdown("### 🧠 Intelligence Core")

            i1, i2 = st.columns(2)

            i1.metric("Intelligence", intelligence)
            i1.progress(min(intelligence, 1.0))

            i2.metric("Stability", stability)
            i2.progress(min(stability, 1.0))

            st.write(f"**Reasoning Mode:** `{mode}`")

            if intelligence > 0.88:
                st.success("Trust Level: HIGH")
            elif intelligence > 0.65:
                st.warning("Trust Level: MEDIUM")
            else:
                st.error("Trust Level: LOW")

        # =====================================================
        # CONFIDENCE SPARKLINE
        # =====================================================
        with spark_placeholder.container():
            if len(confidence_history) > 3:
                st.markdown("#### Confidence Trend")
                st.line_chart(list(confidence_history))

        # =====================================================
        # GRAPH
        # =====================================================
        with graph_placeholder.container():
            fig = build_graph(updated_tree)
            st.plotly_chart(fig, width="stretch")

        prev_conf = updated_state.reasoning_confidence
        time.sleep(0.28)
