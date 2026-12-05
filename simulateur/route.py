"""Définition de la classe Route."""

import math
from .vehicule import Vehicule
from .exceptions import VehiculeDejaPresentError

class Route:
    """Représente une route et les véhicules qui l'empruntent."""

    def __init__(self, nom: str, longueur: float, traffic_light=None) -> None:
        """Initialise une route.

        Args:
            nom: Nom non vide de la route.
            longueur: Longueur strictement positive en kilomètres.

        Raises:
            TypeError: Si un paramètre a un type incorrect.
            ValueError: Si le nom est vide ou la longueur invalide.
        """
        if not isinstance(nom, str):
            raise TypeError("Le nom doit être une chaîne.")

        if not nom.strip():
            raise ValueError("Le nom ne doit pas être vide.")

        if isinstance(longueur, bool) or not isinstance(
            longueur, (int, float)
        ):
            raise TypeError("La longueur doit être numérique.")

        if not math.isfinite(longueur) or longueur <= 0:
            raise ValueError(
                "La longueur doit être finie et strictement positive."
            )

        self.nom = nom
        self.longueur = float(longueur)
        self.vehicules: list[Vehicule] = []
        self.traffic_light = traffic_light

    def ajouter_vehicule(self, vehicule: Vehicule) -> None:
        """Ajoute un véhicule à la route.

        Args:
            vehicule: Véhicule à ajouter.

        Raises:
            TypeError: Si l'objet n'est pas un Vehicule.
            ValueError: Si le véhicule est déjà présent ou si sa
                position dépasse la longueur de la route.
        """
        if not isinstance(vehicule, Vehicule):
            raise TypeError("L'objet doit être un Vehicule.")

        if vehicule in self.vehicules:
            raise VehiculeDejaPresentError("Ce véhicule est déjà sur la route.")
        
        if vehicule.position > self.longueur:
            raise ValueError(
                "La position du véhicule dépasse la route."
            )

        self.vehicules.append(vehicule)


    def mettre_a_jour_vehicules(self, delta_t):
        """Met à jour les positions des véhicules selon le feu.

        Args:
                delta_t: Durée en minutes."""

        for vehicule in self.vehicules:

            if self.traffic_light is not None:
                if not self.traffic_light.can_pass():
                    continue

            vehicule.avancer(delta_t)

            if vehicule.position > self.longueur:
                vehicule.position = self.longueur

                