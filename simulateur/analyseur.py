
"""Module d'analyse statistique du simulateur."""

from .route import Route
from .exceptions import AnalyseImpossibleError


class Analyseur:
    """Effectue des analyses statistiques sur les routes."""

    @staticmethod
    def vitesse_moyenne(route: Route) -> float:
        """Calcule la vitesse moyenne des véhicules d'une route."""

        if not isinstance(route, Route):
            raise TypeError("Un objet Route est nécessaire.")

        try:
            if not route.vehicules:
                raise ZeroDivisionError(
                    "Impossible de calculer la moyenne sur une route vide."
                )

            total = sum(
                vehicule.vitesse for vehicule in route.vehicules
            )

            return total / len(route.vehicules)

        except ZeroDivisionError as erreur:
            raise AnalyseImpossibleError(
                "Calcul de vitesse moyenne impossible."
            ) from erreur
