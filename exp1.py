import pandas as pd
import streamlit as st
data_set=pd.DataFrame(
    {'month':['jan','feb','mar'],
     'food':[3000,2000,5000],
     'ent':[200,500,800],
     'miscel':[6000,4500,3000]
     }
)
print(data_set)
data_set.set_index('month',inplace=True)
st.bar_chart(data_set)