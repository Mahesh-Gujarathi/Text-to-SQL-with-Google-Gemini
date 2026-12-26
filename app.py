from dotenv import load_dotenv
 ##load all the environment variables
load_dotenv()

import streamlit 
import os
import sqlite3

import google.generativeai as genai

## configure our API key

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##FUnction to load google gemini model and provide query as the response

def get_gemini_response(question,prompt):
 model=genai.GenerativeModel('gemini-3.5-flash-lite')
 response=model.generate_content([prompt[0],question])
 return response.text

## Function to retrive query from the sql database
def read_sql_query(sql,db):
 conn=sqlite3.connect(db)
 cur=conn.cursor()
 cur.execute(sql)
 rows=cur.fetchall()
 conn.commit()
 conn.close()
 for row in rows:
  print(row)
 return rows

## Define Your Promt

prompt=["""You are an expert in converting English questions to SQL query!
    The SQL database has the table name STUDENT having the following columns - NAME, CLASS, 
    SECTION, MARKS and Table name Teachers having the following columns - NAME, CLASS, SECTION, AGE \n\nFor example,\nExample 1 - How many entries of records are present?, 
    the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class?, 
    the SQL command will be something like this SELECT * FROM STUDENT 
    where CLASS="Data Science"; 
    also the sql code should not have ``` in beginning or end and sql word in output"""]

## Streamlit App

streamlit.set_page_config(page_title="May I help you to retrive any SQL query")
streamlit.header("Gemini App to Retrive SQL Data")

question=streamlit.text_input("Input: ",key="input")

submit=streamlit.button("Submit")

##if Submit is clicked
if submit:
 response=get_gemini_response(question,prompt)
 print(response)
 response=read_sql_query(response,"student.db")
 streamlit.subheader("The Response is")
 for row in response:
  print(row)
  streamlit.header(row)