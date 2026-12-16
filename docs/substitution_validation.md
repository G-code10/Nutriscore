### Résultats

<img src="./data/clustering.png">

Les résultats du classement se trouvent dans **notebooks/clustering.ipynb** dans la variable df_subs.

#### Échec :

- Miel et substitus incohérent avec le produit de base
- Cookie chocolat noisette et miel ont les même substitus
*précision* : le problème vient de la sub_category du miel : "en:chocolate-biscuits"
- Amandes émondées me propose un produit avec une distance 0.0 sûrement le même produit juste une fiche en doublons.
- Fischsauce me propose des produits avec une distance élevée (pas de candidats proches)
- M&S British Extra Thick Double Cream manquant

#### Réussite : 

- Figues sèches me propose des figues séchées
- Bonbon me propose d'autre bonbons
- Pain de mie sans gluten "pareil"
- Panettone "pareil"
- Jambono à l'os "pareil"
- Noix "pareil"
- Lait de coco "pareil"

### Tableau de compréhension : 

||Pertinent✅|Discutable⚠️|Absurde❌|
|---|---|---|---|
|%|55|30|15|


| Produit | Suggestion | Raison |
|---|---|---|
|Passion fruit| pertinente (✅)| |
|Vitamalt Plus Plus| pertinente (✅)| |
|Paupiette de volaille sauce forestière brocolis purée| absurde (❌)| Me propose un brownie, ce qui est dû à sa sous-catégorie (en:chocolate-cakes) |
|Salade à la Mexicaine au Maïs doux, Poivrons, Riz et Avocat| pertinente (✅)||
|Miel de lavande bio| absurde (❌)| Me propose des biscuit, ce qui est dû à sa sous-catégorie (en:chocolate-biscuits)|
|Cookies pépites chocolat et noisette| pertinente & discutable (✅⚠️)| Même si sur le papier c'est pertinent, il pourrait me proposer des produits différents à cause des problèmes rencontrés sur les sous-catégories (en:chocolate-cakes) |
|Jambonneau à l’os| pertinente (✅)||
|Free range egg mayonnaise| pertinente & discutable (✅⚠️)| Même si cela reste du tartinable, il me propose un produit différents |
|Amandes Émondées| pertinente & discutable (✅⚠️)| Point d'alerte, me propose un doublon en substitution|
|Amandes Grillées Salées| pertinente (✅)||
|Lait de coco| pertinente (✅)||
|Noix| pertinente (✅)||
|M&S British Extra Thick Double Cream| Pas de substitution (❌❌) |car c'est le seul produit dans sa sous-catégorie|
|Fischsauce	| pertinente & discutable (✅⚠️)| distance élevée, pas de candidat proche |
|Red Curry Paste| pertinente & discutable (✅⚠️)|distance élevée, pas de candidat proche|
|Panettone| pertinente (✅)||
|Pain de mie sans gluten| pertinente (✅)||
|Acras de morue| pertinente & discutable (✅⚠️)|Même si cela reste du tartinable, il me propose un produit différents |
|Figues sèches| pertinente (✅)||
|Bonbon au gingembre| pertinente (✅)||

