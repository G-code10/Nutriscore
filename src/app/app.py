import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

def code_empty_stop():
    if code == "" :
        st.error("Le champ est vide")
        st.stop()

st.title("NutriScope")
code = st.text_input("Code-barre")
col_left, col_right = st.columns(2)
with col_left:
    search_product = st.button("Chercher un produit")
with col_right :
    search_score = st.button("Chercher le score")
if  search_product:
    code_empty_stop()

    with st.spinner("Recherche en cours...") :
        try :
            response = requests.get(f"{API_URL}/produits/{code}")
        except requests.exceptions.ConnectionError :
            st.error(f"Le serveur ne répond pas, veuillez réessayez ultrérieurement...")
            st.stop()


    with col_left :
        response.status_code

    if response.status_code == 200:
        r = response.json()
        # r = {
        # "code" : code,
        # "name" : name,
        # "grade" : grade,
        # "group" : group,
        # "energy" : energy,
        # "sugar" : sugar,
        # "saturated_fat" : saturated_fat,
        # "carbohydrates" : carbohydrates,
        # "salt" : salt,
        # "fiber" : fiber,
        # "protein" : protein,
        # }
        st.write(f"Code : {r['code']}")
        st.write(f"Nom : {r['name']}")
        st.write(f"NutriScore : {r['grade']}")
    else :
        message = response.json()["detail"]
        st.error(message)

if search_score :
    code_empty_stop()

    with st.spinner("Recherche en cours...") :
            try :
                response = requests.get(f"{API_URL}/produits/{code}/score")
            except requests.exceptions.ConnectionError :
                st.error(f"Le serveur ne répond pas, veuillez réessayez ultrérieurement...")
                st.stop()

    with col_right :
        response.status_code

    if response.status_code == 200:
        r = response.json()
        # {
        # "code" : code, 
        # "prediction" : pred_score, 
        # "confidence" : conf, 
        # "reliable" : bool(conf > CONFIDENCE_MIN),
        # "grade" : product['nutriscore_grade'],
        # }
        st.write(f"Code : {r['code']}")
        st.write(f"Prédiction : {r['prediction']}")
        if r['reliable'] :
            st.write(f"Fiable")
        else : 
            st.write(f"Pas fiable")
        st.write(f"0 (Incertain) - 1 (Confiant) : {r['confidence']}")
        
    else : 
        message = response.json()["detail"]
        st.error(message)

