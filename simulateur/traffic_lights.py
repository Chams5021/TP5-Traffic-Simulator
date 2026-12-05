
"""Gestion des feux de circulation."""


class TrafficLight:
    """Représente un feu de circulation."""

    ETATS = ("RED", "GREEN", "ORANGE")

    def __init__(
        self,
        light_id: str,
        red_duration: float,
        green_duration: float,
        orange_duration: float
    ) -> None:
        """Initialise un feu de circulation."""

        if not isinstance(light_id, str):
            raise TypeError("light_id doit être une chaîne.")

        if not light_id.strip():
            raise ValueError("light_id ne doit pas être vide.")

        for nom, duree in (
            ("red_duration", red_duration),
            ("green_duration", green_duration),
            ("orange_duration", orange_duration)
        ):
            if isinstance(duree, bool) or not isinstance(duree, (int, float)):
                raise TypeError(f"{nom} doit être un nombre.")

            if duree <= 0:
                raise ValueError(f"{nom} doit être strictement positive.")

        self.light_id = light_id
        self.red_duration = float(red_duration)
        self.green_duration = float(green_duration)
        self.orange_duration = float(orange_duration)

        self.state = "RED"
        self.timer = 0.0

    def get_state(self) -> str:
        """Retourne l'état actuel du feu."""
        return self.state

    def can_pass(self) -> bool:
        """Indique si les véhicules peuvent passer."""
        return self.state == "GREEN"

    def change_state(self) -> None:
        """Passe à l'état suivant et réinitialise le timer."""
        transitions = {
            "RED": "GREEN",
            "GREEN": "ORANGE",
            "ORANGE": "RED"
        }

        self.state = transitions[self.state]
        self.timer = 0.0

    
    def update(self, elapsed_time: float) -> None:
        """Met à jour le feu selon le temps écoulé."""
        import math

        if isinstance(elapsed_time, bool) or not isinstance(
            elapsed_time, (int, float)
        ):
            raise TypeError("elapsed_time doit être un nombre.")

        if not math.isfinite(elapsed_time) or elapsed_time < 0:
            raise ValueError(
                "elapsed_time doit être positif ou nul et fini."
            )

        self.timer += elapsed_time

        durees = {
            "RED": self.red_duration,
            "GREEN": self.green_duration,
            "ORANGE": self.orange_duration
        }

        while self.timer >= durees[self.state]:
            reste = self.timer - durees[self.state]
            self.change_state()
            self.timer = reste


    def reset(self) -> None:
        """Remet le feu à l'état rouge."""
        self.state = "RED"
        self.timer = 0.0



