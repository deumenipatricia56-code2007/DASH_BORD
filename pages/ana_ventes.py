import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

st.title(" ANALYSE des ventes")

df =pd.read_csv("datasets/data_traitee.csv")

choix_de_ville = st.sidebar.selectbox(
    "selectionner une villle de votre choix",
    df['City'].unique(),
    index=0,
)
df_filterd = df[df['City'] == choix_de_ville]
st.markdown(f" VENTES POUR LA VILLE {choix_de_ville}")

produit_top_five = df_filterd[['Product','montant_panier']].groupby('Product').sum()
a_2 = produit_top_five.sort_values(by= 'montant_panier',ascending =False)
b_2 = a_2.reset_index().head()

fig,ax = plt.subplots(figsize=(10,6))
ax.set_xlabel('produits')
ax.set_ylabel('somme des ventes')
ax.set_title('top des 5 produits les plus vendus')
b_3 = ax.bar(
    b_2['Product'],
    b_2['montant_panier'],
    label = b_2['Product'],
    color=['red','yellow','black','green','pink']
)
ax.bar_label(b_3)
ax.legend(title="nom des produits")
st.pyplot(fig)

st.markdown(f"pris vs quantite vendu{choix_de_ville}")
fig1,ax1 =plt.subplots(figsize=(10,4))
sns.scatterplot(data=df_filterd, x="Unit_Price",y="Quantity",ax=ax1)

st.pyplot(fig1)

