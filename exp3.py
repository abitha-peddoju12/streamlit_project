import pandas as pd 
import streamlit as st
import matplotlib.pyplot as plt

#sidebar
st.set_page_config(page_title="DashBoard")
st.sidebar.title("upload csv data")
uploaded_file=st.sidebar.file_uploader("choose a csv file",type="csv")
st.title("DashBoard for csv")
if uploaded_file:
    df=pd.read_csv(uploaded_file)
    st.success("file successfully uploaded")
    st.subheader("data view")
    st.dataframe(df.head())
    st.subheader("histogram")
    numeric_col=df.select_dtypes(include=['float64','int64']).columns.tolist()
    selected_col=st.selectbox("select one",numeric_col)
    fig,ax=plt.subplots()
    df[selected_col].hist(bins=20,ax=ax)
    ax.set_xlabel(selected_col)
    ax.set_ylabel("Frequency")
    st.pyplot(fig)
    

    
    

