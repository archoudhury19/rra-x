import streamlit as st
import time
from ui.dashboard_graph import build_graph   # <-- use correct file


def run_dashboard(controller, state, tree):

    st.set_page_config(layout="wide")
    st.title("🧠 RRA-X — Recursive Reasoning Engine")

    graph_placeholder = st.empty()
    metrics_placeholder = st.empty()

    # ---- STREAM LOOP ----
    for updated_state, updated_tree in controller.run_stream():

        # ---------- METRICS ----------
        with metrics_placeholder.container():
            st.metric("Confidence", round(updated_state.reasoning_confidence, 3))
            st.metric("Coverage", round(updated_state.coverage, 3))
            st.metric("Iteration", updated_state.iteration_count)
            st.metric("Knowledge Gaps", len(updated_state.unresolved_questions))

        # ---------- GRAPH ----------
        with graph_placeholder.container():
            fig = build_graph(updated_tree)
            st.plotly_chart(fig, use_container_width=True)

        time.sleep(0.4)  # smooth animation