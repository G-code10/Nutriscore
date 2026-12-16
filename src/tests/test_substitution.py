import pandas as pd
import pytest
from src.substitution import find_substitutes, SCALED_COLUMNS
code = "0002000002466"
code_ns_a = "00012126"
code_ns_empty = "0008274000078"
code_unknown = "0000000000000"

def make_catalogue() :
    """Un mini-catalogue de pâtes à tartiner, dont on connaît la bonne réponse."""
    catalogue = pd.DataFrame({
        "code" : ["1", "2", "3", "4"],
        "product_name" : ["Pâte E", "Pâte C proche", "Pâte C loin", "Jus A"],
        "sub_category" : ["spreads", "spreads", "spreads", "juices"],
        "nutriscore_grade" : ["e", "c", "c", "a"],
    })
    for column in SCALED_COLUMNS :
        catalogue[column] = [0.0, 0.1, 2.0, 0.0] # "proche" est à 0.1 du produit, "loin" à 2.0
    return catalogue

def test_find_substitutes():
    code = "2"
    catalogue = make_catalogue()

    classement = find_substitutes(code, catalogue)
    assert len(classement) >= 1, "Erreur : la substitution n'a pas fonctionnée"

def test_find_substitutes_empty_results():
    code = "4"
    catalogue = make_catalogue()

    classement = find_substitutes(code, catalogue)
    assert classement.empty, f"Le classement est censé être vide, mais ne l'est pas : {len(classement)} produits"
    assert code not in classement.values, "Erreur : le produit se trouve dans le classement"

def test_substitute_not_in_classement():
    code = "1"
    catalogue = make_catalogue()

    classement = find_substitutes(code, catalogue)
    assert code not in classement.values, "Erreur : le produit se trouve dans le classement"

def test_find_substitutes_jus_not_in_results():
    code = "2"
    catalogue = make_catalogue()
    jus = "4"

    classement = find_substitutes(code, catalogue)
    assert jus not in classement.values,  "Erreur : une sous catégorie différente est dans le classement"

def test_find_substitutes_closest_first():
    code = "1" 
    catalogue = make_catalogue()

    classement = find_substitutes(code, catalogue)
    first = classement.iloc[0]["code"]
    assert first == "2", f"Erreur : à note égale, le plus proche doit passer en premier, premier actuel : {first}"

def test_find_substitutes_unknown_code():
    catalogue = make_catalogue()

    with pytest.raises(ValueError) : 
        find_substitutes("999", catalogue)

