from fastapi.testclient import TestClient
from src.api.main import app


client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200, f"L'API ne répond pas, statut {r.status_code}"

def test_produits_code_capres():
    r = client.get("/produits/0071270381984") # Test sur Câpres
    assert r.status_code == 200, f"Statut attendu 200, statut actuel  {r.status_code}"
    assert r.json()['salt'] is None, f"Le sel ne correspond pas {r.json()['salt']}"

def test_produits_code_eau():
    r = client.get("/produits/3254383004316") # Test sur Eau Cristaline
    assert r.status_code == 200, f"Statut attendu 200, statut actuel  {r.status_code}"
    assert r.json()['name'] == "Eau Cristaline", f"Le nom du produit ne correspond pas {r.json()['name']}"

def test_code_lettre():
    r = client.get("/produits/abc")
    assert r.status_code == 400, f"Statut attendu 400, statut actuel : {r.status_code}"

def test_code_inconnu():
    r = client.get("/produits/0000000000000")
    assert r.status_code == 404, f"Statut attendu 404, statut actuel : {r.status_code}"

def test_produits_score_capres():
    r = client.get("/produits/0071270381984/score") # Test sur Câpres
    assert r.status_code == 200, f"L'API ne répond pas, statut {r.status_code}"
    assert r.json()['reliable'] is False
    
def test_produits_score_eau():
    r = client.get("/produits/3254383004316/score") # Test sur Eau Cristaline
    assert r.status_code == 200, f"L'API ne répond pas, statut {r.status_code}"
    assert r.json()['grade'] == "a"

def test_code_lettre_score():
    r = client.get("/produits/abc/score")
    assert r.status_code == 400, f"Statut attendu 400, statut actuel : {r.status_code}"

def test_code_invalide_score():
    r = client.get("/produits/0000000000000/score")
    assert r.status_code == 404, f"Statut attendu 404, statut actuel : {r.status_code}"