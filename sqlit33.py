import streamlit as st
import sqlite3
import pandas as pd

###################

conn=sqlite3.connect("employee.db",check_same_thread=False)
cursor=conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS employee(id integer,name text,sal integer)""")
conn.commit()
####################
menu=["INSERT","VIEW"]
choice=st.sidebar.selectbox("MENU",menu)
if choice=="INSERT":
    eid=st.number_input("ID")#or _id ur wish
    name=st.text_input("NAME")
    sal=st.number_input("SALARY")
    if st.button("SAVE"):
        cursor.execute("""INSERT INTO employee(id,name,sal)VALUES(?,?,?)""",(eid,name,sal))
        conn.commit()
        st.success("EMPLOYEE ADDED SUCCESSFULLY")
####################
if choice=="VIEW":
   data =cursor.execute("SELECT* FROM employee")
   st.dataframe(data)

import streamlit as st
import sqlite3

# Connect to database
conn = sqlite3.connect("users.db")
c = conn.cursor()

# ---------- CREATE ----------
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")
conn.commit()

st.title("User Registration Module")

# ---------- REGISTER (INSERT) ----------
username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Register"):
    if username == "" or password == "":
        st.warning("All fields are required")
    else:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                  (username, password))
        conn.commit()
        st.success("User Registered Successfully")

# ---------- VIEW ----------
if st.button("View Users"):
    c.execute("SELECT * FROM users")
    data = c.fetchall()
    st.table(data)

conn.close()

   
 
