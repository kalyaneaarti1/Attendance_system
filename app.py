import streamlit as st

st.set_page_config(page_title="Attendance App", layout="centered")

st.title("📘 Smart Attendance Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Student Registration", "Attendance", "Visualization", "Download"]
)

if menu == "Student Registration":
    st.write("Go to terminal and run student_registration.py")

elif menu == "Attendance":
    st.write("Attendance module coming next")

elif menu == "Visualization":
    st.write("Visualization module coming next")

elif menu == "Download":
    st.write("Download module coming next")
