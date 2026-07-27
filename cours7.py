import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="tableau de bord",
    layout="wide",
    initial_sidebar_state="expanded" 
       
)
st.title('TABLEAU DE BORD')
df = pd.read_csv('datasets/ecommerce_dataset.csv')

produit =st.sidebar.selectbox(
    "choississez un produit",
    df['produit'].unique(),
)
date_filterd = df[df['produit']==produit]

col1,col2 = st.columns(2)
col1.metric("age moyen",
            f"{date_filterd["âge"].mean():2f}",
            border=True
)

col2.metric(
    "revenu moyen",
    f"{date_filterd["revenu_mensuel"].mean():.2f}",
    border=True
)
a =date_filterd[['sexe','client_id']].groupby('sexe').count().reset_index()
fig ,ax =plt.subplots(figsize = (10,5))
ax.set_xlabel("sexe")
ax.set_ylabel("nombre de client")

b =ax.bar(a['sexe'],a['client_id'],label =a['sexe'],color =['blue','yellow'],
          width= 0.5)
ax.bar_label(b,padding= 2 )
st.pyplot(fig)
st.write(date_filterd)