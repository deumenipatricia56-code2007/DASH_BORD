import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st .title("PANDAS")

NOTES = {
    "nom":["pierre","jean","paul"],
    "age":[20,12,14],
    "genre":["homme","homme","homme"]



}

#note = pd.read_csv("")

df = pd.DataFrame(NOTES)

st.write("1.dataframe")
st.dataframe(df)

st.write("1-table")
st.table(df)

st.write("1-write")
st.write(df)

st.title("MATPLOLIB")

x  = np.linspace(0,10,100)
y  = np.sin(x)

fig,ax = plt.subplots(figsize = (10,5))
ax.set_title("courbe des ventes")
ax.set_xlabel("mois")
ax.set_ylabel("ventes")
ax.plot(x,y)

st.pyplot(fig)