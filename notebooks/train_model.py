import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
FEATURES_PATH = PROJECT_ROOT / "data" / "features.parquet"
MODEL_PATH = PROJECT_ROOT / "data" / "models" / "nutriscore_forest.joblib"
import joblib
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

SEED = 42
TEST_SIZE = 0.2
TARGET = 'nutriscore_grade'
FEATURES = [
    TARGET,
    'nutriscore_score',        
    'code', 
    'product_name', 
    'completeness',
    'split',
]

df = pd.read_parquet(FEATURES_PATH)

X = df[df['split'] == "train"]
y = X[TARGET]
X = X.drop(columns=FEATURES)

forest = Pipeline([
    ('imputer', SimpleImputer(strategy='median', add_indicator=True)),
    ('model', RandomForestClassifier(n_estimators=100, random_state=SEED, n_jobs=-1)) # 100 arbres qui votent
])

# Entraînement
forest.fit(X, y)

if not MODEL_PATH.parent.exists() :
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(forest, MODEL_PATH)

print(f"{MODEL_PATH.stat().st_size / 1_000_000} Mo")

loaded_model = joblib.load(MODEL_PATH)
sample = X.head(100)
predictions_forest = forest.predict(sample)
predictions_loaded = loaded_model.predict(sample)
assert (predictions_forest == predictions_loaded).all(), "Le modèle envoyé et le modèle chargé ne correspondent pas"

print("Modèle sauvegardé et vérifié")