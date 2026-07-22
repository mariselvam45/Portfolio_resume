import streamlit as st
from server import get_marks

st.title("🎓 Student Information Assistant (MCP)")

st.write("Enter student name to view marks.")

name = st.text_input("Student Name")

if st.button("Search"):

    result = get_marks(name)

    if result:

        st.success("Student Details Found")

        st.write("### Marks")

        for subject, mark in result.items():
            st.write(f"**{subject}:** {mark}")

    else:
        st.error("Student not found")