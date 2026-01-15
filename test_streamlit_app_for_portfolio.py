import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Config: Remove padding to fit nicely in your IframeWidget
st.set_page_config(layout="wide", page_title="Portfolio Demo")

# 2. Header
st.title("RAG Visualization Engine")
st.caption("Live Interactive Panel Test • Maninder Singh")

# 3. Interactivity Test
col1, col2 = st.columns(2)
with col1:
    temperature = st.slider("Model Temperature", 0.0, 1.0, 0.7)
with col2:
    tokens = st.number_input("Max Tokens", 100, 2000, 512)

# 4. Chart Test (Reactive)
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['Query', 'Retrieval', 'Generation']
)
st.line_chart(chart_data)

st.success(f"System Active: Running with Temp {temperature}")