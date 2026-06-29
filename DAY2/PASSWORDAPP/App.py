import streamlit as st
st.title("Password Analyzer")
password=st.text_input("enter the password",type="password")
#st.button("validate")
if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and special and digit:
        st.success("strong password.Thank you!")
    else:
        st.error("Inavalid Password!")

        if len(password)<8:
            st.write("Passwrod must contain atleast 8 charactor")
        if not upper:
            st.write("Must contain a uppercase")
        if not lower:
            st.write("Must conatin a lower case")
        if not digit:
            st.write("Must contain digit")
        if not special:
            st.write("MUst contain special")