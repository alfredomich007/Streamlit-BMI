import streamlit as st

# Header, subheader
st.header("This is a header")
st.subheader("This is a subheader")

# Text
st.text("Hello GeeksForGeeks!!!")

# markdown
st.markdown("## This is a markdown")

# Success, info, warning, error & exception
st.success("Success")

st.info("Information")

st.warning("Warning")

st.error("Error")

exp = ZeroDivisionError("Trying to divide by Zero")
st.exception(exp)

# write
st.write("Text with write")