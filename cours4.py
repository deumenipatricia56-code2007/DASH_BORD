import streamlit as  st

if "compteur" not in st.session_state:
    st.session_state["compteur"] = 0

if st.button("icrementer le compteur "):
    st.session_state["compteur"] = st.session_state["compteur"] + 1
    
st.write(f"le compteur est a {st.session_state['compteur']}")