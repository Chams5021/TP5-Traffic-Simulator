"""Tests unitaires de la classe Simulation."""

import pytest
from simulateur import Vehicule, Route, Simulation
from simulateur.simulation import Simulation
from simulateur.exceptions import ConfigurationError



def creer_simulation():
    route = Route("Route A", 10)
    v = Vehicule("V1", 60)
    route.ajouter_vehicule(v)
    return Simulation([route]), v


def test_creation_simulation():
    route = Route("Route A", 10)
    simulation = Simulation([route])

    assert simulation.routes == [route]
    assert simulation.tour_actuel == 0


def test_simulation_tours_valides():
    simulation, v = creer_simulation()

    simulation.lancer(5, 1)

    assert simulation.tour_actuel == 5
    assert v.position == pytest.approx(5)


def test_simulation_zero_tour():
    simulation, v = creer_simulation()

    simulation.lancer(0, 1)

    assert simulation.tour_actuel == 0
    assert v.position == 0


def test_simulation_route_respectee():
    route = Route("Route A", 2)
    v = Vehicule("V1", 60)
    route.ajouter_vehicule(v)
    simulation = Simulation([route])

    simulation.lancer(10, 1)

    assert v.position == 2


def test_nombre_tours_negatif():
    simulation, _ = creer_simulation()

    with pytest.raises(ValueError):
        simulation.lancer(-1)


def test_nombre_tours_non_entier():
    simulation, _ = creer_simulation()

    with pytest.raises(TypeError):
        simulation.lancer(2.5)


def test_simulation_sans_route():
    with pytest.raises(ValueError):
        Simulation([])


def test_simulation_avec_objet_invalide():
    with pytest.raises(TypeError):
        Simulation(["Route A"])


def test_duree_negative_refusee():
    simulation, _ = creer_simulation()

    with pytest.raises(ValueError):
        simulation.lancer(1, -1)


def test_duree_invalide_meme_sans_tour():
    simulation, _ = creer_simulation()

    with pytest.raises(ValueError):
        simulation.lancer(0, -1)


def test_tours_cumules():
    simulation, v = creer_simulation()

    simulation.lancer(2, 1)
    simulation.lancer(3, 1)

    assert simulation.tour_actuel == 5
    assert v.position == pytest.approx(5)

def test_charger_configuration_valide(tmp_path):
    fichier = tmp_path / "config_reseau.json"
    fichier.write_text(
        '{"n_tours": 10, "delta_t": 1}',
        encoding="utf-8"
    )

    config = Simulation.charger_configuration(fichier)

    assert config["n_tours"] == 10
    assert config["delta_t"] == 1


def test_fichier_configuration_absent():
    with pytest.raises(ConfigurationError):
        Simulation.charger_configuration("fichier_inexistant.json")


def test_configuration_json_invalide(tmp_path):
    fichier = tmp_path / "config.json"
    fichier.write_text("{json invalide", encoding="utf-8")

    with pytest.raises(ConfigurationError):
        Simulation.charger_configuration(fichier)


def test_configuration_parametre_manquant(tmp_path):
    fichier = tmp_path / "config.json"
    fichier.write_text('{"n_tours": 10}', encoding="utf-8")

    with pytest.raises(ConfigurationError):
        Simulation.charger_configuration(fichier)

def test_simulation_routes_type_invalide():
    with pytest.raises(TypeError):
        Simulation("Route A")


def test_simulation_route_dupliquee():
    route = Route("Route A", 10)

    with pytest.raises(ValueError):
        Simulation([route, route])


def test_duree_type_invalide():
    simulation, _ = creer_simulation()

    with pytest.raises(TypeError):
        simulation.lancer(1, "rapide")


@pytest.mark.parametrize(
    "contenu",
    [
        "[]",
        '{"n_tours": "dix", "delta_t": 1}',
        '{"n_tours": 10, "delta_t": "rapide"}',
        '{"n_tours": -1, "delta_t": 1}',
        '{"n_tours": 10, "delta_t": -1}'
    ]
)
def test_configuration_valeurs_invalides(tmp_path, contenu):
    fichier = tmp_path / "config_invalide.json"
    fichier.write_text(contenu, encoding="utf-8")

    with pytest.raises(ConfigurationError):
        Simulation.charger_configuration(fichier)