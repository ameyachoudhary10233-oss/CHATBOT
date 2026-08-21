# 1.Project Name: streamlit
# import streamlit as st
# st.title("Hello World")
# st.header("Welcome to my page")
# main = st.text_input("Input your data")
# st.write("You entered:", main)
# if st.button("click me"):
#     st.write("button is clicked")
# age = st.number_input("enter age: ")
# age = st.slider("enter your age ",1,100)
# course = st.selectbox("choose your courses: ",["java","c++","c","python"])
# agree = st.checkbox("agree")
# gender = st.radio("choose your gender",["male","female"])
# description = st.text_area("enter your descrpition ")
# uploaded_file = st.file_uploader("choose a file",type = ["txt","pdf","png","jpg"])
# st.sidebar.title("sidebar")
# st.sidebar.selectbox("choose your course",["java","c++","c","python"])
# col1,col2 = st.columns(2)
# with col1:
#     st.header("input")
# with col2:
#     st.header("output")
# prompt=st.chat_input("enter your message")
# if prompt:
#     with st.chat_message("user"):
#         st.write(prompt)
#     with st.chat_message("assistant"):
#         st.write("most handsome person int the world is ameya!")    


# 2.Project Name: ollama
# import ollama
# question=input("ask your question:")
# response = ollama.chat(
#     model="llama3.2",
#     messages=[
#         {
#             "role":"user",
#             "content":question
#         }
#     ]
# )
# answer=response["message"]["content"]
# print(answer)


# 3.Project Name: streamlit with ollama
# import streamlit as st
# import ollama
# st.title("chat with ollama")
# question=st.text_input("ask your question:")
# response=ollama.chat(
#     model="llama3.2",
#     messages=[
#         {
#             "role":"user",
#             "content":question
#         }
#     ]
# )
# answer=response["message"]["content"]
# st.write(answer)

# 3.1 Project Name: streamlit with ollama chat 2
import streamlit as st
import ollama
question=st.chat_input("ask your question:")
if question:
    with st.chat_message("user"):
        st.write(question)
        response=ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role":"user",
                    "content":question
                }
                ]
        )
        answer=response["message"]["content"]
        with st.chat_message("assistant"):
            st.write(answer)

