import streamlit as st
import pandas as pd
import math
import matplotlib.pyplot as plt
import seaborn as sns

st.title("VUE GLOBALE")

df =pd.read_csv("datasets/data_traitee.csv")
col1,col2,col3 = st.columns(3)
col4,col5,col6 = st.columns(3)

col1.metric(
    "CHIFFRE D'AFFAIRE TOTAL  fcfa",
    (f"{df['montant_panier'].sum()} FCFA"),
    border= True,
)
col2.metric(
    "NOMBRE DE VENTES",
    len(df),
    border= True,
)
col3.metric(
    "NOMBres de clients uniques",
    len(df['Customer_ID'].unique()),
    border= True,
)
col4.metric(
    "NOMBres de ville",
    len(df['City'].unique()),
    border= True,
)
col5.metric(
    "NOMBres de commerciaux",
    len(df['Sales_Rep'].unique()),
    border= True,
)
col6.metric(
    "panier moyen fcfa",
    (f"{math.ceil(df['montant_panier'].mean())} FCFA"),
    border= True,
)
st.markdown("## VENTES PAR VILLE")

vente_ville = df[['City','montant_panier']]
a = vente_ville.groupby("City").sum().reset_index().sort_values(by='montant_panier',ascending=False)

fig,ax =plt .subplots(figsize =(10,6))
ax.set_xlabel('villes')
ax.set_ylabel("somme des ventes")
ax.set_title(" ventes par ville ")
b= ax.bar (
    a['City'],
    a['montant_panier'],
    label = a['City'],
    color = ['red','blue','yellow','green']
)
ax.bar_label(b)
ax.legend(title = 'nom de la ville')
st.pyplot(fig)

st.markdown("## REPARTITION PAR METHODE DE PAIEMENT")
vente_par = df[['Payment_Method','montant_panier']]
a_1 = vente_par.groupby('Payment_Method').sum().reset_index()
b_1 = a_1.sort_values('montant_panier',ascending=False)
fig1,ax1= plt.subplots(figsize =(2,2))
ax1.pie(b_1['montant_panier'], labels= b_1['Payment_Method'],autopct='%1.1f%%')
st.pyplot(fig1)

st.markdown("## TOP DES 05 PRODUITS LES PLUS VENDUS")
product_top = df[['Product','montant_panier']]
a_2 = product_top.groupby('Product').sum().reset_index()
b_2 = a_2.sort_values('montant_panier',ascending=False)

fig2,ax2= plt.subplots(figsize =(10,5))
ax.set_xlabel('Produits')
ax.set_ylabel("somme des ventes")
ax.set_title("top des produits les plus vendus")
b_3= ax2.bar (
    b_2['Product'],
    b_2['montant_panier'],
    label = b_2['Product'],
    color = ['red','blue','yellow','green','black']
)
ax2.bar_label(b_3)
ax.legend(title=' nom des produits')
st.pyplot(fig2)

st.markdown("DISTIBUTION DES PRIX")
fig3,ax3 =plt.subplots(figsize=(10,6))
sns.histplot(data=df ,x="Unit_Price",kde=True,ax=ax3)
st.pyplot(fig3)

