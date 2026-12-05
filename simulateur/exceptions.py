
"""Exceptions personnalisées du package simulateur."""

class SimulateurError(Exception):
    """Exception de base du package."""

class VehiculeDejaPresentError(SimulateurError, ValueError):
    """Un véhicule est déjà présent sur la route."""

class RoutePleineError(SimulateurError, ValueError):
    """La route a atteint sa capacité maximale."""

class RouteInexistanteError(SimulateurError):
    """La route demandée n'existe pas."""

class ConfigurationError(SimulateurError):
    """Erreur lors de la lecture de la configuration."""

class AnalyseImpossibleError(SimulateurError):
    """Calcul statistique impossible."""

