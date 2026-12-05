
import pytest

from simulateur.analyseur import Analyseur
from simulateur.route import Route
from simulateur.vehicule import Vehicule
from simulateur.exceptions import AnalyseImpossibleError


def test_vitesse_moyenne_normale():
    route = Route("A1", 100)
    route.ajouter_vehicule(Vehicule("V1", 60))
    route.ajouter_vehicule(Vehicule("V2", 120))

    resultat = Analyseur.vitesse_moyenne(route)

    assert resultat == 90


def test_vitesse_moyenne_route_vide():
    route = Route("A1", 100)

    with pytest.raises(AnalyseImpossibleError):
        Analyseur.vitesse_moyenne(route)


def test_analyseur_objet_invalide():
    with pytest.raises(TypeError):
        Analyseur.vitesse_moyenne("A1")
