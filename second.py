import email_validator
import streamlit as st
user_input = st.text_area("Enter your Email id :")
def check(email):
    if re.fullmatch(pattern,email):
        return "Valid Email Id"
    else:
        return "Invalid Email Id"
    
if(st.button("check")):
        response = check(user_input)
        st.success(response)