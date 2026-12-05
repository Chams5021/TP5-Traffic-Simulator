"""Définition de la classe Simulation."""
import json
from pathlib import Path

from .exceptions import ConfigurationError

from .route import Route
import math


class Simulation:
    """Exécute une simulation sur une ou plusieurs routes."""

    def __init__(self, routes: list[Route]) -> None:
        """Initialise une simulation.

        Args:
            routes: Liste non vide de routes.

        Raises:
            TypeError: Si routes contient des objets invalides.
            ValueError: Si aucune route n'est fournie.
        """
        if not isinstance(routes, list):
            raise TypeError("routes doit être une liste.")

        if not routes:
            raise ValueError("La simulation exige au moins une route.")

        if any(not isinstance(route, Route) for route in routes):
            raise TypeError("Chaque élément doit être une Route.")

        if len({id(route) for route in routes}) != len(routes):
            raise ValueError("Une route ne doit apparaître qu'une fois.")

        self.routes = routes
        self.tour_actuel = 0

    def lancer(self, n_tours: int, delta_t: float = 1) -> None:
        """Exécute plusieurs tours de simulation.

        Args:
            n_tours: Nombre de tours, entier positif ou nul.
            delta_t: Durée de chaque tour en minutes.

        Raises:
            TypeError: Si les paramètres ont des types incorrects.
            ValueError: Si n_tours ou delta_t est invalide.
        """
        if isinstance(n_tours, bool) or not isinstance(n_tours, int):
            raise TypeError("n_tours doit être un entier.")

        if n_tours < 0:
            raise ValueError("n_tours doit être positif ou nul.")

        if isinstance(delta_t, bool) or not isinstance(delta_t, (int, float)):
            raise TypeError("delta_t doit être un nombre.")

        if not math.isfinite(delta_t) or delta_t < 0:
            raise ValueError("delta_t doit être un nombre fini positif ou nul.")

        for _ in range(n_tours):
            for route in self.routes:
                route.mettre_a_jour_vehicules(delta_t)

            self.tour_actuel += 1

    
    @staticmethod
    def charger_configuration(chemin="config_reseau.json"):
        """Charge les paramètres depuis un fichier JSON."""
        try:
            with open(chemin, "r", encoding="utf-8") as fichier:
                configuration = json.load(fichier)

            if not isinstance(configuration, dict):
                raise ValueError("La configuration doit être un objet JSON.")

            n_tours = configuration["n_tours"]
            delta_t = configuration["delta_t"]

            if isinstance(n_tours, bool) or not isinstance(n_tours, int):
                raise ValueError("n_tours doit être un entier.")

            if isinstance(delta_t, bool) or not isinstance(delta_t, (int, float)):
                raise ValueError("delta_t doit être numérique.")

            if n_tours < 0 or not math.isfinite(delta_t) or delta_t < 0:
                raise ValueError("Les paramètres de configuration sont invalides.")

            return configuration

        except FileNotFoundError as erreur:
            raise ConfigurationError(
                f"Fichier de configuration introuvable : {chemin}"
            ) from erreur

        except json.JSONDecodeError as erreur:
            raise ConfigurationError(
                "Le fichier de configuration contient un JSON invalide."
            ) from erreur

        except KeyError as erreur:
            raise ConfigurationError(
                f"Paramètre manquant dans la configuration : {erreur}"
            ) from erreur

        except ValueError as erreur:
            raise ConfigurationError(
                f"Configuration invalide : {erreur}"
            ) from erreur

