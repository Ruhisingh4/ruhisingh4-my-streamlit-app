import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import random

st.set_page_config(page_title="Smart Traffic Flow Simulation", layout="wide")

st.title("🚦 Smart Traffic Flow Simulation")
st.write("This demo shows how AI-based smart signals reduce congestion by adjusting signal timings in real-time.")

# ----------- Create Graph (roads + intersections) ---------------
G = nx.DiGraph()
G.add_edges_from([
    ("A", "B"), ("B", "C"), ("C", "D"), ("A", "D"), ("B", "E"), ("E", "D")
])

# ----------- Traffic load simulation ----------------
def simulate_traffic():
    traffic_levels = {node: random.randint(10, 100) for node in G.nodes()}
    return traffic_levels

def calculate_signal_timings(traffic):
    total = sum(traffic.values())
    timings = {node: round((traffic[node] / total) * 120, 2) for node in G.nodes()}
    return timings

if st.button("Run Simulation"):
    traffic = simulate_traffic()
    timings = calculate_signal_timings(traffic)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🚗 Traffic Density at Junctions")
        fig, ax = plt.subplots()
        nx.draw(G, with_labels=True, node_color=list(traffic.values()), node_size=1000, cmap=plt.cm.Reds, ax=ax)
        st.pyplot(fig)
        st.write(traffic)

    with col2:
        st.subheader("⏱️ Optimized Signal Timings (seconds)")
        fig2, ax2 = plt.subplots()
        nx.draw(G, with_labels=True, node_color=list(timings.values()), node_size=1000, cmap=plt.cm.Greens, ax=ax2)
        st.pyplot(fig2)
        st.write(timings)

st.info("Click **Run Simulation** to generate real-time traffic density and optimized smart signal timings.")
