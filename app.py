import os
import shutil
import streamlit as st
from core.clone_repo import clone_repository
from core.parser import get_python_files
from core.reviewer import review_code, chunk_code
from core.confidence import confidence_label
from core.report import generate_markdown_report


st.set_page_config(
    page_title="AI Code Review Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Code Review Agent")
st.write("Analyze public GitHub repositories using AI-powered code review.")

repo_url = st.text_input("Enter GitHub Repository URL")


if st.button("Analyze Repository"):

    if not repo_url:
        st.warning("Please enter a GitHub repository URL.")
        st.stop()

    path = None  # initialize for cleanup safety

    with st.spinner("Cloning repository and analyzing code..."):

        try:
            path = clone_repository(repo_url)
            python_files = get_python_files(path)

            if not python_files:
                st.error("No Python files found.")
                st.stop()

            total_issues = 0
            high_severity = 0
            verify_count = 0
            all_results = []

            for file_path in python_files:

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        code = f.read()

                    # Prevent Groq token overflow
                    code_chunk = chunk_code(code)

                    review_results = review_code(code_chunk)

                    all_results.append((file_path, review_results))

                    for item in review_results:
                        total_issues += 1

                        if item.get("severity") == "High":
                            high_severity += 1

                        confidence = item.get("confidence", 0)
                        label = confidence_label(confidence)

                        if label == "VERIFY THIS":
                            verify_count += 1

                except Exception as file_error:
                    st.warning(f"Skipped {os.path.basename(file_path)}: {file_error}")

            st.success(f"Found {len(python_files)} Python files.")

            # Metrics Dashboard
            col1, col2, col3 = st.columns(3)

            col1.metric("Total Issues Found", total_issues)
            col2.metric("High Severity Issues", high_severity)
            col3.metric("Needs Verification", verify_count)

            st.divider()

            # Download Report
            report_content = generate_markdown_report(repo_url, all_results)

            st.download_button(
                label="📥 Download Review Report",
                data=report_content,
                file_name="ai_code_review_report.md",
                mime="text/markdown"
            )

            st.divider()

            # Results Section
            st.subheader("📋 Review Results")

            for file_path, review_results in all_results:

                file_name = os.path.basename(file_path)

                with st.expander(f"📄 {file_name}", expanded=False):

                    for item in review_results:

                        confidence = item.get("confidence", 0)
                        label = confidence_label(confidence)

                        issue_text = f"""
Issue: {item.get('issue')}

Severity: {item.get('severity')}

Confidence: {confidence}

Label: {label}

Suggestion: {item.get('suggestion')}
"""

                        if label == "VERIFY THIS":
                            st.warning(issue_text)
                        else:
                            st.info(issue_text)

        except Exception as e:
            st.error(f"Application Error: {e}")

        finally:
            if path and os.path.exists(path):
                shutil.rmtree(path, ignore_errors=True)