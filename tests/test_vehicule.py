"""Tests unitaires de la classe Vehicule."""

import pytest
from simulateur import Vehicule


def test_creation_vehicule():
    v = Vehicule("V1", 60)
    assert v.identifiant == "V1"
    assert v.vitesse == 60
    assert v.position == 0


def test_avancer_une_minute():
    v = Vehicule("V1", 60)
    v.avancer(1)
    assert v.position == pytest.approx(1)


def test_avancer_zero_minute():
    v = Vehicule("V1", 60)
    v.avancer(0)
    assert v.position == 0


def test_avancer_vitesse_nulle():
    v = Vehicule("V1", 0)
    v.avancer(10)
    assert v.position == 0


@pytest.mark.parametrize("vitesse", [-1, float("inf"), float("nan")])
def test_vitesse_invalide(vitesse):
    with pytest.raises(ValueError):
        Vehicule("V1", vitesse)


def test_identifiant_vide():
    with pytest.raises(ValueError):
        Vehicule("", 60)


def test_duree_negative():
    v = Vehicule("V1", 60)
    with pytest.raises(ValueError):
        v.avancer(-1)


def test_type_duree_invalide():
    v = Vehicule("V1", 60)
    with pytest.raises(TypeError):
        v.avancer("une minute")


def test_position_initiale_invalide():
    with pytest.raises(ValueError):
        Vehicule("V1", 60, -2)


def test_boolean_refuse_comme_vitesse():
    with pytest.raises(TypeError):
        Vehicule("V1", True)


@pytest.mark.parametrize(
    "vitesse, resultat_attendu",
    [
        (50, 50.0),       # Cas normal 1
        (120, 120.0),     # Cas normal 2
        (0, 0.0),         # Cas limite
        (-10, ValueError),  # Cas invalide 1
        ("rapide", TypeError)  # Cas invalide 2
    ]
)
def test_creation_vehicule_parametree(vitesse, resultat_attendu):

    if isinstance(resultat_attendu, type) and issubclass(
        resultat_attendu, Exception
    ):
        with pytest.raises(resultat_attendu):
            Vehicule("V001", vitesse)
    else:
        vehicule = Vehicule("V001", vitesse)
        assert vehicule.vitesse == resultat_attendu

def test_identifiant_type_invalide():
    with pytest.raises(TypeError):
        Vehicule(123, 60)


def test_avancer_avec_vitesse_modifiee_invalide():
    v = Vehicule("V1", 60)
    v.vitesse = -10

    with pytest.raises(ValueError):
        v.avancer(1)


def test_avancer_avec_position_modifiee_invalide():
    v = Vehicule("V1", 60)
    v.position = -5

    with pytest.raises(ValueError):
        v.avancer(1)


def test_avancer_resultat_infini():
    v = Vehicule("V1", 1)
    v.vitesse = 1e308

    with pytest.raises(ValueError):
        v.avancer(1e308)