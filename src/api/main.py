from fastapi import FastAPI, HTTPException
from pathlib import Path
from pydantic import BaseModel, Field

import time
import joblib
import pandas as pd 

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
PARQUET_PATH = PROJECT_ROOT / "data" / "clean" / "cleaned_data.parquet"
FEATURES_PATH = PROJECT_ROOT / "data" / "features.parquet"
MODEL_PATH = PROJECT_ROOT / "data" / "models" / "nutriscore_forest.joblib"
COLUMNS_PRODUCT = [
    "code",
    "product_name", 
    "nutriscore_grade", 
    "nova_group",
    "energy-kcal_100g", 
    "sugars_100g", 
    "saturated-fat_100g", 
    "carbohydrates_100g",
    "salt_100g", 
    "fiber_100g", 
    "proteins_100g",
]

TARGET = 'nutriscore_grade'
FEATURES = [
    TARGET,
    'nutriscore_score',        
    'code', 
    'product_name', 
    'completeness',
    'split',
]

CONFIDENCE_MIN = 0.6

def value_or_none(value):
    """Récupère une valeur, si np.nan valeur -> None, autrement, si "float" elle est arrondie à 2.

    Retourne la valeur."""
    if pd.isna(value) :
        return None
    if isinstance(value, float):
        value = round(value, 2)
    return value

df = pd.read_parquet(PARQUET_PATH)

before = time.perf_counter()
model = joblib.load(MODEL_PATH)
after = time.perf_counter()
loading_time = round((after - before), 2)
print(f"Le temps pour charger le modèle est de {loading_time}s")

app = FastAPI(title="NutriScope",description="Une app qui accompagne les utilisateurs dans leur quotidien, qui leur permet de récupérer des données sur un produits et de comprendre ce qu'ils mangent, de pouvoir comparer et opter pour un choix plus sain pour eux. Données provenant de Open Food Facts, licence ODbL", version="0.1.0")

############################
# Route /health
############################

@app.get(
        "/health", 
        description="Donne le statut : ok (200) si le serveur est en place")
def get_statut():
    return {"statut" : "ok"}

class ProductOut(BaseModel):
    code : str = Field(description="Code-barre du produit, sert de clé pour rechercher un produit", examples=['0071270381984'])                    # toujours présent : c'est la clé de recherche
    name : str | None = Field(description="Nom du produit", examples=['Câpres'])             # certaines fiches n'ont pas de nom
    grade : str | None = Field(description="NutriScore de 'a' à 'e'", examples=['a', 'b','c','d','e'])            # "a" à "e", ou rien si le produit n'a pas de Nutri-Score
    group : int | None = Field(description="Nova_group, 1 à 4 degrés de transformation du produit, 1 = aliments bruts ou peu transformés, 2 = Ingrédients culinaires transformés, 3 = Aliments transformés, 4 = Aliments ultra-transformés", examples=[1, 2, 3, 4])            # NOVA : 1, 2, 3 ou 4 (jamais 3.5), ou rien
    energy : float | None = Field(description="Énergie en kcal / 100g", examples=[580.0, 787.0])
    sugar : float | None = Field(description="Sucre en g / 100g", examples=[10.3, 60.7])
    saturated_fat : float | None = Field(description="Gras saturé en g / 100g", examples=[10.3, 60.7])
    carbohydrates : float | None = Field(description="Glucide en g / 100g", examples=[10.3, 60.7])
    salt : float | None = Field(description="Sel en g / 100g", examples=[10.3, 60.7])
    fiber : float | None = Field(description="Fibre en g / 100g", examples=[10.3, 60.7])
    protein : float | None = Field(description="Protéine en g / 100g", examples=[10.3, 60.7])

############################
# Route /produits/code
############################

# Pour les test de code : 0071270381984 (Câpres)
@app.get(
        "/produits/{code}", 
        response_model=ProductOut, 
        description="Récupère un code et retourne les informations du produit : code, name, grade, group, energy, sugar, saturated_fat, carbohydrates, salt, fiber, protein",
        responses={
        404 : {"description" : "Aucun produit n'a ce code"},
        400 : {"description" : "Code invalide, vérifiez le format : 0-9"},
        },)
def get_product_infos(code:str):
    mask = df['code'] == code
    loc_code = df.loc[mask]

    # Gestion des erreurs : longueur insuffisante, inconnu, invalide
    if code.isdigit() and loc_code.empty:
        raise HTTPException(status_code=404, detail="Produit inconnu")
    if loc_code.empty :
        raise HTTPException(status_code=400, detail="Code invalide")
    
    # Puisque tout va bien, je peux commencer à récupérer le code dans mon DF avec les bonnes colonnes
    match_code = df.loc[mask, COLUMNS_PRODUCT]
    product = match_code.iloc[0]

    # J'attribue et j'applique ma fonction value_or_none(value) à chaque donnée récupérée.
    code = value_or_none(product['code'])
    name = value_or_none(product['product_name'])
    grade = value_or_none(product['nutriscore_grade'])
    group = value_or_none(product['nova_group'])
    energy = value_or_none(product['energy-kcal_100g'])
    sugar = value_or_none(product['sugars_100g'])
    saturated_fat = value_or_none(product['saturated-fat_100g'])
    carbohydrates = value_or_none(product['carbohydrates_100g'])
    salt = value_or_none(product['salt_100g'])
    fiber = value_or_none(product['fiber_100g'])
    protein = value_or_none(product['proteins_100g'])

    # Je renvois un JSON détaillé
    return {
        "code" : code,
        "name" : name,
        "grade" : grade,
        "group" : group,
        "energy" : energy,
        "sugar" : sugar,
        "saturated_fat" : saturated_fat,
        "carbohydrates" : carbohydrates,
        "salt" : salt,
        "fiber" : fiber,
        "protein" : protein,
        }

class ScoreOut(BaseModel):
    code : str = Field(description="Code-barre du produit, sert de clé pour rechercher un produit et faire la prédiction", examples=["0071270381984"]) 
    prediction : str = Field(description="Prédiction du grade NutriScore, de 'a' à 'e'", examples=["a", "b", "c", "d", "e"])
    confidence : float = Field(description="Taux de confiance dans la prédiction entre 0 et 1", examples=[0.45, 0.65])
    reliable : bool = Field(description=f"La prédiction est-elle fiable ? Oui(True) ou non(False), le tout défini par un seuil de 'confidence' : {CONFIDENCE_MIN}", examples=[False, True])
    grade : str | None = Field(description="Grade d'origine dans la base de donnée Open Food Facts, licence ODbL, de 'a' à 'e'", examples=["a", "b", "c", "d", "e"])

############################
# Route /produits/code/score
############################

# Pour les test de code : 0071270381984 (Câpres)
@app.get(
        "/produits/{code}/score", 
        response_model=ScoreOut, 
        description="Grace à un modèle entraîné, établi une prédiction du grade NutriScore, retourne : code, prediction, confidence, reliable, grade",
        responses={
        404 : {"description" : "Aucun produit n'a ce code"},
        400 : {"description" : "Code invalide, vérifiez le format : 0-9"},
        },)
def get_score(code:str):
    mask = df['code'] == code
    loc_code = df.loc[mask]

    # Gestion des erreurs : longueur insuffisante, inconnu, invalide
    if code.isdigit() and loc_code.empty:
        raise HTTPException(status_code=404, detail="Produit inconnu")
    if loc_code.empty :
        raise HTTPException(status_code=400, detail="Code invalide")
    
    
    # Retirer les colonnes interdites.
    product = loc_code.iloc[0]
    row = {}
    
    for col in model.feature_names_in_:
        if col.startswith("food_group_"):
            row[col] = col.replace("food_group_", "") == product['food_group']
        else :
            row[col] = product[col]
    product_to_predict = pd.DataFrame([row])
    pred_score = model.predict(product_to_predict)[0]
    conf = model.predict_proba(product_to_predict).max()

    return {
        "code" : code, 
        "prediction" : pred_score, 
        "confidence" : conf, 
        "reliable" : bool(conf > CONFIDENCE_MIN),
        "grade" : product['nutriscore_grade'],
        }