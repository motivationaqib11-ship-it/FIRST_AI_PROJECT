
# SGR Simple Calculator - Professional UI
import streamlit as st
st.set_page_config(page_title="SGR Simple Calculator", page_icon="🧮", layout="centered")
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0e7ff, #f8fafc);
}
.main .block-container {
    max-width: 700px;
    padding-top: 2rem;
}
.calculator-title {
    background: linear-gradient(90deg, #172554, #2563eb);
    padding: 25px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}
.calculator-title h1 {
    color: white;
}
.stButton > button {
    width: 100%;
    border-radius: 10px;
    min-height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<div class="calculator-title">
<h1>🧮 SGR Simple Calculator</h1>
<p>Modern • Smart • Professional</p>
</div>
""", unsafe_allow_html=True)
st.subheader("Enter Your Numbers")
if "num1" not in st.session_state:
    st.session_state.num1 = 0.0
if "num2" not in st.session_state:
    st.session_state.num2 = 0.0
if "operation" not in st.session_state:
    st.session_state.operation = "Addition (+)"
def reset_calculator():
    st.session_state.num1 = 0.0
    st.session_state.num2 = 0.0
    st.session_state.operation = "Addition (+)"
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("First Number", key="num1")
with col2:
    num2 = st.number_input("Second Number", key="num2")
operation = st.selectbox("Select Operation", ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)"], key="operation")
col1, col2 = st.columns(2)
with col1:
    calculate = st.button("Calculate")
with col2:
    st.button("Reset", on_click=reset_calculator)
if calculate:
    if operation == "Addition (+)":
        result = num1 + num2
    elif operation == "Subtraction (-)":
        result = num1 - num2
    elif operation == "Multiplication (*)":
        result = num1 * num2
    elif operation == "Division (/)":
        if num2 == 0:
            st.error("Cannot divide by zero!")
            result = None
        else:
            result = num1 / num2
    if result is not None:
        st.success(f"Result: {result}")

