import streamlit as st
name=st.text_input("Enter Player Name ")
score=st.number_input("Enter Your Score ")

if st.button("Submit"):
    with open("score.txt","a") as file:
        file.write(f"Name:{name}, score:{score}")
    st.success(f"Your score is saved name: {name} score: {score} Note: Data is Parmenet")
if st.button("See All Players"):
    with open("score.txt","r") as file:
        st.info(file.read())    