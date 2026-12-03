# Prérequis :
Lancer le pipeline pour créer features.parquet

## Entraînement

Ensuite train_model.py afin d'entraîner et d'exporter notre modèle dans data/.

Seulement à partir de maintenant les fonctionnalité même du projet sont disponibles.

## Lancer les pytest 

```python
pytest .\src\tests\test_api.py -v
```
afin de vérifier que tout fonctionne correctement

## Lancer l'API : 

```python
uvicorn src.api.main:app --reload
```
*Ctrl + clic* sur le lien. Lire la doc Swagger

### Documentation API

#### Swagger

<img src="./cadrage/asset/Swagger.png">

#### Route - /produits/{code}/score

<img src="./cadrage/asset/Swagger_route.png">

#### Schéma - ScoreOut

<img src="./cadrage/asset/Swagger_ScoreOut.png">

## Tableau de latence :

|  |  route | median_score en ms|
| -- |--|--|
|0 | health  |   3.15165
|1 | code    |   27.68410
|2 | score   |   50.42815

## Route problématique :

Pour l'assistant, les routes qui nécessiteront plus de temps retardera donc la réception, le traitement et donc la réponse.

``` python
f"/produits/{code}/score"
```

### Piste d'amélioration :

Ne pas charger le model à chaque requête différente, créer un partage entre des requêtes qui ont une même base. 

```python
f"/produits/{code}/score"
f"/produits/{code}"
```

