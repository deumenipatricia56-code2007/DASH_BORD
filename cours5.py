import streamlit as st

with st.form("formulaire"):
    nom = st.text_input("Nom:")
    age = st.number_input("Age:")
    
    submit = st.form_submit_button("envoyer")
    
if submit:
    st.write(f"bonjour {nom} vous avez {age} ans.")