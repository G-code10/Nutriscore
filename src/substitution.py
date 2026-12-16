import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PARQUET_PATH = PROJECT_ROOT / "data" / "clean" / "cleaned_data.parquet"
sys.path.insert(0, str(PROJECT_ROOT))

SUBSTITUTION_PATH = PROJECT_ROOT / "data" / "substitution"
CATALOGUE_PATH = SUBSTITUTION_PATH / "catalogue.parquet"

SCALED_COLUMNS = [
    "scaled_energy-kcal_100g",
    "scaled_carbohydrates_100g",
    "scaled_sugars_100g",
    "scaled_fat_100g",
    "scaled_saturated-fat_100g",
    "scaled_salt_100g",
    "scaled_proteins_100g",
]

def find_substitutes(code:str, catalogue:pd.DataFrame, n=3) :
    """Renvoie les n produits de la même sous-catégorie, de même grade voir mieux notés, classés par note puis par proximité."""
    matches = catalogue[catalogue["code"] == code]
    if matches.empty:
        raise ValueError(f"Produit introuvable dans le catalogue : {code}")
    product = matches.iloc[0]
    
    candidates = catalogue[(catalogue["sub_category"] == product["sub_category"]) & (catalogue["code"] != code)].copy() # Ne pas mettre le produit dans ses propres substitution

    candidates = candidates[candidates['nutriscore_grade'] <= product['nutriscore_grade']]

    points = candidates[SCALED_COLUMNS]
    origin = product[SCALED_COLUMNS]
    candidates["distance"] = ((points - origin) **2).sum(axis=1) **0.5

    classement = candidates.sort_values(["nutriscore_grade", "distance"]).head(n)
    return classement