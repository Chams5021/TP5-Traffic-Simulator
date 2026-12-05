"""Définition de la classe Vehicule."""

class Vehicule:
    """Représente un véhicule se déplaçant sur une route.

    Attributes:
        identifiant (str): Identifiant unique du véhicule.
        vitesse (float): Vitesse en kilomètres par heure.
        position (float): Position sur la route en kilomètres.
    """

    def __init__(
        self,
        identifiant: str,
        vitesse: float,
        position: float = 0.0
    ) -> None:
        """Initialise un véhicule.

        Args:
            identifiant: Identifiant non vide.
            vitesse: Vitesse positive ou nulle, en km/h.
            position: Position initiale, en kilomètres.

        Raises:
            ValueError: Si l'identifiant est vide ou si une valeur
                numérique est négative ou non finie.
            TypeError: Si les types des paramètres sont incorrects.
        """
        import math

        if not isinstance(identifiant, str):
            raise TypeError("L'identifiant doit être une chaîne.")

        if not identifiant.strip():
            raise ValueError("L'identifiant ne doit pas être vide.")

        for nom, valeur in (
            ("vitesse", vitesse),
            ("position", position)
        ):
            if isinstance(valeur, bool) or not isinstance(
                valeur, (int, float)
            ):
                raise TypeError(f"{nom} doit être un nombre.")

            if not math.isfinite(valeur) or valeur < 0:
                raise ValueError(
                    f"{nom} doit être un nombre fini positif ou nul."
                )

        self.identifiant = identifiant
        self.vitesse = float(vitesse)
        self.position = float(position)

    def avancer(self, delta_t: float) -> None:
        """Fait avancer le véhicule pendant une durée donnée."""
        import math

        if isinstance(delta_t, bool) or not isinstance(delta_t, (int, float)):
            raise TypeError("delta_t doit être un nombre.")

        if not math.isfinite(delta_t) or delta_t < 0:
            raise ValueError("delta_t doit être positif ou nul.")

        if not math.isfinite(self.vitesse) or self.vitesse < 0:
            raise ValueError("La vitesse du véhicule est invalide.")

        if not math.isfinite(self.position) or self.position < 0:
            raise ValueError("La position du véhicule est invalide.")

        nouvelle_position = self.position + self.vitesse * delta_t / 60

        if not math.isfinite(nouvelle_position):
            raise ValueError("La nouvelle position est invalide.")

        self.position = nouvelle_position

