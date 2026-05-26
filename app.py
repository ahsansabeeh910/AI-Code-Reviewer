import streamlit as st
import pandas as pd
import plotly.express as px

from utils.parser import check_syntax
from utils.complexity import analyze_complexity
from utils.security import security_scan
from utils.bug_detector import detect_bugs
from utils.optimizer import optimization_suggestions
from models.codebert_model import explain_code


st.set_page_config(
    page_title="AI Code Reviewer",
    layout="wide"
)

st.title("AI Code Reviewer")

uploaded_file = st.file_uploader(
    "Upload Python File",
    type=["py"]
)

code_input = st.text_area(
    "Or Paste Code Here",
    height=300
)

code = ""

if uploaded_file:

    code = uploaded_file.read().decode("utf-8")

elif code_input:

    code = code_input

if st.button("Analyze Code"):
    if code.strip() == "":

        st.warning("Please provide code.")

    else:

        with st.spinner("Analyzing code..."):

            explanation = explain_code(code)

            syntax = check_syntax(code)

            complexity = analyze_complexity(code)

            security = security_scan(code)

            bugs = detect_bugs(code)

            optimization = optimization_suggestions(code)

        st.subheader("AI Explanation")

        st.info(explanation)

        st.subheader("Syntax Analysis")

        st.write(syntax)

        st.subheader("Complexity Analysis")

        for item in complexity:

            st.write(item)

        st.subheader("Security Scan")
        st.code(security)

        st.subheader("Bug Detection")

        for item in bugs:

            st.warning(item)

        st.subheader("Optimization Suggestions")

        for item in optimization:

            st.success(item)

        chart_df = pd.DataFrame({
            "Metric": [
                "Readability",
                "Security",
                "Optimization",
                "Maintainability"
            ],
            "Score": [8, 7, 7, 8]
        })

        fig = px.bar(
            chart_df,
            x="Metric",
            y="Score"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )