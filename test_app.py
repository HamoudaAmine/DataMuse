import streamlit as st

st.title("Hello World Test")
st.write("This is a simple test to see if Streamlit works")

if st.button("Click me"):
    st.success("Button clicked!")