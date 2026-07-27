import streamlit as st

if st .button("clique ici"):
   st.write("good morning")

choixcheck = st.checkbox("afficher texte")

if choixcheck:
    st.write("hello colllegues")
    
choixradio = st.radio("choisir une ville",
                      ["paris","londorn","france","doubai"]
)
st.write(f"vous etes actuellement a {choixradio}")   

choixselect = st.selectbox("choisir une ville",
                      ["paris","londorn","allemangne","RCA"]
)
st.write(f"votre pays prefere est {choixselect}") 


age = st.slider("quel est votre age",0,100,25)
st.write(f"vous avez {age} ans ")

nom = st.text_input(" QUEL EST VOTRE NOM ")
st.write(f"votre nom est {nom}")  

message = st.text_area("ECRIVEZ VOTRE  MESSAGE")
st.write(f"votre message est {message}")
print("bonjour")