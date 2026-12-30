import pandas as pd
import streamlit as st

import db

st.set_page_config(page_title="Student DBMS", layout="wide")
st.title("Student database")
conn = db.connect()

add, view, report, remove = st.tabs(["Add or update", "Records", "Report", "Delete"])

with add:
    with st.form("marks"):
        roll = st.text_input("Roll number")
        name = st.text_input("Name")
        course = st.text_input("Course")
        marks = st.number_input("Marks", 0, 100, step=1)
        if st.form_submit_button("Save marks"):
            try:
                db.save_marks(conn, roll, name, course, int(marks))
                st.success("Marks saved.")
            except ValueError as error:
                st.error(str(error))

with view:
    data = pd.DataFrame(db.records(conn), columns=["Roll no", "Name", "Course", "Marks"])
    query = st.text_input("Search by roll number or name")
    if query:
        hit = (data["Roll no"].str.contains(query, case=False, regex=False)
               | data["Name"].str.contains(query, case=False, regex=False))
        data = data[hit]
    st.dataframe(data, hide_index=True)

with report:
    stats = pd.DataFrame(db.course_report(conn),
                         columns=["Course", "Average", "Top mark", "Pass %"])
    if stats.empty:
        st.info("Add marks to see the report.")
    else:
        st.dataframe(stats, hide_index=True)
        st.bar_chart(stats, x="Course", y="Average")

with remove:
    target = st.text_input("Roll number to delete")
    sure = st.checkbox("Yes, delete this student and their marks")
    if st.button("Delete student", disabled=not sure):
        if db.delete_student(conn, target):
            st.success("Student deleted. Refresh to update the other tabs.")
        else:
            st.error("No student has that roll number.")
