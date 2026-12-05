"""Tests unitaires de la classe Route."""

import pytest
from simulateur import Vehicule, Route


def test_creation_route():
    route = Route("Route A", 10)
    assert route.nom == "Route A"
    assert route.longueur == 10
    assert route.vehicules == []


def test_ajouter_vehicule():
    route = Route("Route A", 10)
    v = Vehicule("V1", 60)

    route.ajouter_vehicule(v)

    assert v in route.vehicules


def test_ajouter_deux_vehicules():
    route = Route("Route A", 10)
    v1 = Vehicule("V1", 60)
    v2 = Vehicule("V2", 30)

    route.ajouter_vehicule(v1)
    route.ajouter_vehicule(v2)

    assert len(route.vehicules) == 2


def test_vehicule_duplique_refuse():
    route = Route("Route A", 10)
    v = Vehicule("V1", 60)

    route.ajouter_vehicule(v)

    with pytest.raises(ValueError):
        route.ajouter_vehicule(v)


@pytest.mark.parametrize("longueur", [0, -1, float("inf"), float("nan")])
def test_longueur_invalide(longueur):
    with pytest.raises(ValueError):
        Route("Route A", longueur)


def test_nom_route_vide():
    with pytest.raises(ValueError):
        Route(" ", 10)


def test_objet_non_vehicule_refuse():
    route = Route("Route A", 10)

    with pytest.raises(TypeError):
        route.ajouter_vehicule("V1")


def test_vehicule_ne_depasse_pas_la_route():
    route = Route("Route A", 1)
    v = Vehicule("V1", 120)

    route.ajouter_vehicule(v)
    route.mettre_a_jour_vehicules(1)

    assert v.position == pytest.approx(1)
    assert v.position <= route.longueur


def test_position_initiale_au_bout_de_la_route():
    route = Route("Route A", 10)
    v = Vehicule("V1", 60, position=10)

    route.ajouter_vehicule(v)
    route.mettre_a_jour_vehicules(1)

    assert v.position == 10



def test_route_avec_fixture(route_valide):
    assert route_valide.nom == "Autoroute A1"
    assert route_valide.longueur == 100


def test_ajouter_vehicule_avec_fixtures(
    route_valide, vehicule_valide
):
    route_valide.ajouter_vehicule(vehicule_valide)

    assert len(route_valide.vehicules) == 1
    assert route_valide.vehicules[0] is vehicule_valide


def test_nom_route_type_invalide():
    with pytest.raises(TypeError):
        Route(123, 10)


def test_longueur_route_type_invalide():
    with pytest.raises(TypeError):
        Route("Route A", "longue")


def test_vehicule_position_depasse_route():
    route = Route("Route A", 10)
    vehicule = Vehicule("V1", 60, position=15)

    with pytest.raises(ValueError):
        route.ajouter_vehicule(vehicule)