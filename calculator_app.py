import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Modern Calculator",
    page_icon="🧮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
html, body, .stApp, .main {
    min-height: 100vh;
    background: radial-gradient(circle at top left, rgba(96,165,250,0.18), transparent 22%), linear-gradient(135deg,#020617,#071829);
    color: #e2e8f0;
}
.stApp {
    background-color: transparent;
}
.title {
    text-align: center;
    color: #ffffff;
    font-size: clamp(2.8rem, 4vw, 4.8rem);
    font-weight: 800;
    margin-bottom: 10px;
    text-shadow: 0 16px 35px rgba(96,165,250,0.22);
}
.calculator-box {
    background: rgba(15, 23, 42, 0.96);
    padding: 34px;
    border-radius: 28px;
    box-shadow: 0 32px 80px rgba(0, 0, 0, 0.35);
    border: 1px solid rgba(148, 163, 184, 0.16);
}
.result-box {
    background: linear-gradient(90deg, #2563eb, #8b5cf6);
    color: #f8fafc;
    padding: 24px;
    border-radius: 20px;
    font-size: 1.55rem;
    font-weight: 700;
    text-align: center;
    margin-top: 22px;
    border: 1px solid rgba(255, 255, 255, 0.18);
}
.history-box {
    background: rgba(15, 23, 42, 0.92);
    color: #e2e8f0;
    padding: 22px;
    border-radius: 22px;
    margin-top: 26px;
    border: 1px solid rgba(148, 163, 184, 0.16);
}
.history-item {
    padding: 12px 16px;
    border-radius: 14px;
    margin-bottom: 10px;
    background: rgba(148, 163, 184, 0.08);
    color: #e2e8f0;
    font-size: 0.98rem;
    line-height: 1.6;
}
.stButton>button {
    background: linear-gradient(90deg, #6366f1, #0ea5e9);
    color: #ffffff;
    border: none;
    border-radius: 16px;
    padding: 0.95rem 1.3rem;
    box-shadow: 0 18px 38px rgba(56, 189, 248, 0.25);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.stButton>button:hover {
    transform: translateY(-1px);
    box-shadow: 0 22px 46px rgba(56, 189, 248, 0.30);
}
.stButton>button:focus {
    outline: none;
    box-shadow: 0 0 0 3px rgba(96, 165, 250, 0.25);
}
.stNumberInput, .stSelectbox {
    border: 1px solid rgba(148, 163, 184, 0.24) !important;
    border-radius: 16px !important;
    background: rgba(15, 23, 42, 0.9) !important;
    padding: 12px 14px !important;
    color: #f8fafc !important;
}
.stNumberInput input, .stSelectbox select {
    background: transparent !important;
    color: #f8fafc !important;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🧮 Smart Calculator</div>',
            unsafe_allow_html=True)

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

# Calculator Card
st.markdown('<div class="calculator-box">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter First Number", value=0.0)

with col2:
    num2 = st.number_input("Enter Second Number", value=0.0)

operation = st.selectbox(
    "Select Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "Power",
        "Modulus"
    ]
)

result = None

if st.button("Calculate 🚀", use_container_width=True):

    if operation == "Addition":
        result = num1 + num2

    elif operation == "Subtraction":
        result = num1 - num2

    elif operation == "Multiplication":
        result = num1 * num2

    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero")

    elif operation == "Power":
        result = num1 ** num2

    elif operation == "Modulus":
        result = num1 % num2

    if result is not None:

        st.markdown(
            f'<div class="result-box">Result = {result}</div>',
            unsafe_allow_html=True
        )

        st.session_state.history.append(
            f"{num1} {operation} {num2} = {result}"
        )

st.markdown('</div>', unsafe_allow_html=True)

# History Section
st.markdown("### 📜 Calculation History")

if st.session_state.history:

    st.markdown('<div class="history-box">',
                unsafe_allow_html=True)

    for item in reversed(st.session_state.history):
        st.markdown(
            f'<div class="history-item">{item}</div>',
            unsafe_allow_html=True
        )

    st.markdown('</div>',
                unsafe_allow_html=True)

    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()

# Footer
st.markdown("---")
st.markdown(
    "<center>Developed with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)
