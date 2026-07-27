import streamlit as st

st.set_page_config(
    page_title= " TABLEAU DE BORD",
    page_icon = '🚀',
    layout="wide",
    initial_sidebar_state="expanded",

)

pg =st.navigation([
    st.Page("pages/overview.py",title=" VUE GLOBALE",icon="📊"),
    st.Page("pages/ana_ventes.py",title=" ANALYSE VENTES",icon="📈"),
    st.Page("pages/ana_com.py",title=" ANALYSE commerciaux",icon="👥"),
    st.Page("pages/ana_tem.py",title=" ANALYSE temporelle",icon="📅"), 
])

pg.run()