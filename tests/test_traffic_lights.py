import pytest
from simulateur.traffic_lights import TrafficLight


def test_creation_feu():
    feu = TrafficLight("F1", 30, 20, 5)

    assert feu.light_id == "F1"
    assert feu.get_state() == "RED"
    assert feu.timer == 0
    assert feu.can_pass() is False


@pytest.mark.parametrize(
    "red, green, orange",
    [
        (0, 20, 5),
        (30, 0, 5),
        (30, 20, 0),
        (-1, 20, 5),
        (30, -2, 5),
        (30, 20, -3),
    ],
)
def test_durees_invalides(red, green, orange):
    with pytest.raises(ValueError):
        TrafficLight("F1", red, green, orange)


def test_changement_etat():
    feu = TrafficLight("F1", 30, 20, 5)

    feu.change_state()
    assert feu.get_state() == "GREEN"

    feu.change_state()
    assert feu.get_state() == "ORANGE"

    feu.change_state()
    assert feu.get_state() == "RED"

    assert feu.timer == 0

def test_transition_automatique():
    feu = TrafficLight("F1", 30, 20, 5)

    feu.update(30)
    assert feu.get_state() == "GREEN"

    feu.update(20)
    assert feu.get_state() == "ORANGE"

    feu.update(5)
    assert feu.get_state() == "RED"


def test_timer_restant_apres_transition():
    feu = TrafficLight("F1", 30, 20, 5)

    feu.update(35)

    assert feu.get_state() == "GREEN"
    assert feu.timer == 5

@pytest.mark.parametrize(
    "state, expected",
    [
        ("RED", False),
        ("GREEN", True),
        ("ORANGE", False),
    ],
)
def test_can_pass_selon_etat(state, expected):
    feu = TrafficLight("F1", 30, 20, 5)

    while feu.get_state() != state:
        feu.change_state()

    assert feu.can_pass() is expected

def test_reset():
    feu = TrafficLight("F1", 30, 20, 5)

    feu.change_state()
    feu.update(10)
    feu.reset()

    assert feu.get_state() == "RED"
    assert feu.timer == 0
    assert feu.can_pass() is False

from simulateur.route import Route
from simulateur.vehicule import Vehicule


@pytest.mark.parametrize(
    "state, should_move",
    [
        ("RED", False),
        ("ORANGE", False),
        ("GREEN", True),
    ],
)
def test_comportement_vehicule_selon_feu(state, should_move):
    feu = TrafficLight("F1", 30, 20, 5)

    while feu.get_state() != state:
        feu.change_state()

    route = Route("Route A", 10, traffic_light=feu)
    vehicule = Vehicule("V1", 60)
    route.ajouter_vehicule(vehicule)

    route.mettre_a_jour_vehicules(1)

    if should_move:
        assert vehicule.position > 0
    else:
        assert vehicule.position == 0