import streamlit as st
import pandas as pd
import numpy as np

# App Configuration
st.set_page_config(page_title="StatMaster Pro", layout="wide")

# Custom CSS for UI/UX
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #007bff; color: white; }
    .reportview-container .main .block-container { padding-top: 2rem; }
    </style>
    """, unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("📚 StatMaster Pro")
role = st.sidebar.radio("Select Role:", ["Teacher Mode", "Student Mode"])
menu = st.sidebar.selectbox("Feature Menu", 
    ["Notes Generator", "Problem Solver", "Visual Lab", "Quiz Center", "Slide Export"])

st.title(f"🚀 {menu} ({role})")

if menu == "Notes Generator":
    topic = st.text_input("Enter Statistical Topic (e.g., Central Limit Theorem)", "Normal Distribution")
    if st.button("Generate Graduate Notes"):
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Theory & Definitions")
            st.write(f"The **{topic}** is a fundamental concept in probability theory.")
            st.latex(r"f(x | \mu, \sigma^2) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}")
        with col2:
            st.subheader("Properties & Assumptions")
            st.info("1. Symmetry around the mean\n2. Area under curve = 1\n3. Empirical Rule (68-95-99.7)")
        
        st.download_button("Download PDF Notes", "PDF Content Here", file_name=f"{topic}_Notes.pdf")

elif menu == "Problem Solver":
    st.subheader("Bayes' Theorem Calculator")
    p_a = st.number_input("P(A) - Prior Probability", 0.01)
    p_b_given_a = st.number_input("P(B|A) - Likelihood", 0.99)
    p_b_given_not_a = st.number_input("P(B|not A) - False Positive", 0.05)

    if st.button("Solve Step-by-Step"):
        # Calculation
        p_not_a = 1 - p_a
        result = (p_b_given_a * p_a) / ((p_b_given_a * p_a) + (p_b_given_not_a * p_not_a))
        
        st.success(f"Final Probability P(A|B): {round(result, 4)}")
        st.write("**Steps:**")
        st.latex(r"P(A|B) = \frac{P(B|A)P(A)}{P(B)}")
        st.write(f"1. Substitution: ({p_b_given_a} * {p_a}) / ...")
        st.write(f"2. Interpretation: There is a {round(result*100, 2)}% chance the event occurred.")

elif menu == "Visual Lab":
    st.subheader("Interactive Distribution Plot")
    sample_size = st.slider("Sample Size", 10, 1000, 100)
    data = np.random.normal(0, 1, sample_size)
    st.bar_chart(data)
    st.write("This visual demonstrates how as 'n' increases, the distribution stabilizes.")

elif menu == "Quiz Center":
    st.subheader("Quick Knowledge Check")
    q1 = st.radio("What happens to the standard error as sample size increases?", 
                 ["Increases", "Decreases", "Stays the same"])
    if st.button("Submit Answer"):
        if q1 == "Decreases":
            st.balloons()
            st.success("Correct! Standard Error = σ / √n")
        else:
            st.error("Incorrect. Try again!")

elif menu == "Slide Export":
    st.info("Generating PPTX structure for: Statistics 101 Lecture")
    st.code("""
    Slide 1: Title & Introduction
    Slide 2: Mathematical Foundation
    Slide 3: Visual Proofs
    Slide 4: Real-world Applications
    """, language="markdown")
    st.button("Export to PowerPoint (.pptx)")
