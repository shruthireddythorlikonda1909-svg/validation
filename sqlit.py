import streamlit as st
import sqlite3
import pandas as pd
conn=sqlite.connect("student.db",check_same_thread=false)
cursor=conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXIT student{
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
phone TEXT,
department TEXT,
year INTEGER
}
""")
conn.commit()
st.title("Student Management System")
menu=["Add Student","View Student","Update Student","Delete Student"]
choice=st.sidebar,Selectbox("Menu",menu)
if choice=="Add New Student":
st.subheader("Add New Student")
name=st.text _input("Name")
email=st.text _input("email")
phone=st.text _input("phone")
department=st.text _input("departent",["CSE","AIML","DS","ECE"])
year=st.selectbox("year",[1,2,3,4])
if st.button("Save Student"):
    cursor.execute(
        "INSERT INTO student name,email,phone,department,year",
        (name,email,phone,department,year)
        )
