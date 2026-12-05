
import pytest

from simulateur.vehicule import Vehicule
from simulateur.route import Route


@pytest.fixture
def route_valide():
    """Crée une route valide."""
    return Route("Autoroute A1", 100)


@pytest.fixture
def vehicule_valide():
    """Crée un véhicule valide."""
    return Vehicule("V001", 60, 0)

