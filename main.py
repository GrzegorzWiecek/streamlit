import streamlit as st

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

import pandas as pd

df = pd.read_csv("./data/sample.csv")
st.dataframe(df)

st.metric(label="metric label", value=900, delta=20, delta_color="inverse")
st.metric(label="metric label", value=900, delta=20, delta_color="normal")

st.line_chart(df, x="year", y=['col1', 'col2', 'col3'])
st.area_chart(df, x="year", y=['col1', 'col2'])
st.bar_chart(df, x="year", y=['col1', 'col2', 'col3'])






