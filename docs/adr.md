# Architecture Decision Record (ADR)

## Modèle Nutri-score

### Contexte

Le jeu de donnée que nous offre OFF n'est pas toujours au complet pour le nutriscore (grade), c'est ce sur quoi se concentre notre modèle. Proposer un nutriscore lorsqu'il n'y en a pas.

### Options

Pour se faire, plusieurs modèles ont été testés : 

| |modèle	|f1_macro	|f1_macro_std	|accuracy	|balanced_accuracy	|fit_time	|score_time|
|---|---|---|---|---|---|---|---|
|0	|Classe majoritaire	|0.089	|0.000	|0.287	|0.200	|0.084	|0.214|
|1	|Hasard stratifié	|0.200	|0.001	|0.226	|0.200	|0.084	|0.291|
|2	|Arbre de décision : 3	|0.360	|0.001	|0.521	|0.415	|0.538	|0.288|
|3	|Arbre de décision : 8	|0.740	|0.002	|0.773	|0.738	|1.010	|0.284|
|4	|Régression logistique	|0.730	|0.001	|0.764	|0.730	|4.235	|0.335|
|5	|**Forêt aléatoire**	|**0.911**	|0.001	|0.925	|0.909	|**5.425**	|0.582|
|6	|HistGradientBoosting	|0.900	|0.008	|0.917	|0.900	|5.962	|0.315|
|7	|XGBoost	|0.911	|0.001	|0.926	|0.910	|7.986	|0.299|
|8	|LightGBM	|0.900	|0.001	|0.917	|0.900	|4.809	|0.623|
|9	|**LightGBM réglé**	|**0.931**	|0.001	|0.943	|0.931	|**22.868**|	2.356|

#### Comparaison des modèles 

Prédictions des nutriscores.

##### Forêt aléatoire : 

| | col_0	|a	|b	|c	|d	|e	|
|---|---|---|---|---|---|---|			
|**nutriscore_grade** |**a**	|**0.93**	|0.05	|0.02	|0.00	|0.00|
| | **b**	|0.08	|**0.80**	|0.11	|0.00	|0.00|
| | **c**	|0.01	|0.03	|**0.91**	|0.04	|0.00|
| | **d**	|0.00	|0.00	|0.03	|**0.94**	|0.03|
| | **e**	|0.00	|0.00	|0.01	|0.03	|**0.96**|

*Comment lire le tableau : En difficulté pour prédire un Nutriscore "b", 80% des cas la prédiction est correct, le modèle a prédit à 8% vers "a" et 11% vers "c".* 

*Est-ce dû aux erreurs de données ? Son hésitation entre deux scores ? À la catégorie du produits ?*

##### LightGBM réglé :

| |col_0	|a	|b	|c	|d	|e|
|---|---|---|---|---|---|---|				
| **nutriscore_grade** |**a**	|**0.94**	|0.04	|0.02	|0.00	|0.00|
| |**b**	|0.06	|**0.87**	|0.06	|0.00	|0.00|
| |**c**	|0.01	|0.03	|**0.92**	|0.03	|0.00|
| |**d**	|0.00	|0.00	|0.02	|**0.96**	|0.02|
| |**e**	|0.00	|0.00	|0.01	|0.02	|**0.98**|

*On constate une évolution positive sur la prédiction entre la forêt et le modèle LGBM*

### Décision


Sur quel modèle s'orienter ?

**Mes choix :**

|modèle	|f1_macro	|f1_macro_std	|accuracy	|balanced_accuracy	|fit_time	|score_time|
|---|---|---|---|---|---|---|
|Forêt aléatoire	|0.911	|0.001	|0.925	|0.909	|5.425	|0.582|
|XGBoost	|0.911	|0.001	|0.926	|0.910	|7.986	|0.299|
|LightGBM réglé	|0.931	|0.001	|0.943	|0.931	|33.842	|3.260|

**Comparaison de taille & latence :**

| | modèle	|taille_mo	|latence_1_produit_ms|
|---|---|---|---|
|0|	Forêt aléatoire	|765.80	|17.08|
|1| XGBoost         |2.24   |2.95|
|2|	LightGBM réglé	|34.41	|2.54|

**Le choix final :**

NutriScope utilise LightGBM réglé pour prédire le Nutri-score

### Conséquences

Positif :
- Précision
- Poids en Mo (22 fois plus petit que la forêt)
- Meilleur score sur "b"
- Moins d'hésitation
- Basse latence sur 1 produit (7 fois plus rapide que la Forêt)

Point d'amélioration : 
- Précision entre les nutriscore proche (a->b, b->c, ...)
- 

### Révision

Ce qui nous pousserait à changer d'avis : 
- Seuil de latence : 5ms pour 1 produit
- Baisse de précision : < 0.920

## Front

### Décision sur la tech

L'équipe connait HTML & JS, même du PHP. Cependant au vu du retard sur le projet et pour gagner en productivité, nous utiliserons **Streamlit**.

#### Positif :

- Rapidité
- Template
- Python (langage déjà présent dans le projet)

#### Négatif :

- Visuel simplifié
- Personnalisation