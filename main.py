import streamlit as st
import pandas as pd
from streamlit import multiselect

df = pd.read_csv("./data/sample.csv")
text_area = st.text_area(label="Enter your text",
    value="",
    height=200,
    placeholder="Type here...")
text_imput = st.text_area(label="imputation", placeholder="text to impute")
st.text(f"text_imput is: {text_imput}")
numer_input = st.number_input("Enter a number",
    min_value=0,
    max_value=100,
    value=10,
    step=1)
button = st.button(label="Primary", type="primary")
button2 = st.button(label="Secondary", type="secondary")
if button:
    st.text("text")
if button2:
    st.text("text2")

checkbox = st.checkbox(label="checkbox")
if checkbox:
    st.text("checked")
else:
    st.text("not checked")

radio = st.radio(label="radio", options=df.columns[1:], horizontal=True)
st.text(radio)
st.line_chart(df, x="year", y=radio)

select = st.selectbox("choose", options=df.columns[1:])
st.bar_chart(df, x="year", y=select)

multiselect = st.multiselect("choose", options=df.columns[1:])
st.text(multiselect)
st.write(multiselect)
st.area_chart(df, x="year", y=multiselect)

slider = st.slider(label="slider", min_value=0, max_value=100, step=10, value=10)
st.text(slider)


st.divider()
st.title("Title")
st.header("header")
st.subheader("subheader")
st.markdown("markdown, **markdown**")
st.caption("Caption")
st.code("""import streamlit as st
pd.read_excel()""")
st.text("text")
st.latex("x = (2+2)/6^3")
st.write('write')
st.divider()




st.dataframe(df)

st.metric(label="metric label", value=900, delta=20, delta_color="inverse")
st.metric(label="metric label", value=900, delta=20, delta_color="normal")










