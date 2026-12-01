# TP1 - Démarrage
<hr>

## Choix du format
<hr>

Nous avons choisi le format .parquet, c'est le format le plus léger entre le CSV de 9Go et celui-ci de 7.2Go. <br>

Nous l'avons choisi pour sa capacité à lire les colonnes séparémment. Sa réputation sur ses performance nous a confirmé dans cette direction.

# TP2 - PRofiling & périmètre

Renseigné les valeurs vides sur la majorité des colonnes dans le perimetre.
Il faudra vérifier les colonnes s'approchant des 0% de valeur nulles, ceci est surement dû au fait que la colonnes ont un formattage pré-établi, il faudra éclater la structure et récupérer les valeurs nulles présentes sur les différents éléments de la structure.

## TP14 - Predire le nutriscore :

### Fiches Fausses : 

#### Produit : 

L'eau cristaline : graisse 39/100 et carbohydrates 46/100, 45/100 sucres

#### Interprétation :

L'eau noté E, pourtant avec ces nutriments le modèle reste cohérent.

#### Quoi faire ?

Règle de nettoyage : 0kcal pour de l'eau

### Notes opposées :

#### Produit : 

Sésam & tahin complet

#### Interprétation :

La différence notable est la présence plus élevée de sel dans le Tahin complet, autrement peu de différence. 

#### Quoi faire ?

À part mettre un tampon "Attention", je ne vois pas quoi faire pour le moment.

### Cas particuliers :

#### Produit : 

WHEY 3XL

#### Interprétation :

W3XL est un produit protéiné en général 27.2g / 30g ce qui correspond à son 92g / 100g de protéine.

Capers, Non Pareil	e	a	0.450	4	40.0(kcal)	0.0	0.00	NaN	0.000000	0.000000

Pratiquement aucun nutriment > 0 et pourtant est noté E

#### Quoi faire ?

Face à un produit comme "Capers", c'est compliqué, car si ce n'était que le nutriscore_grade qui posait problème, or là il nous manque une valeur importante (salt), mis à part le kcal le reste est à 0.0... 
Je pense qu'il est mieux d'écarter ce genre de produits. que ce soit pour l'entraînement