# Package Python — Simulateur de trafic routier

## 1. Présentation

Le package `simulateur` permet de modéliser le déplacement de véhicules sur un réseau routier simplifié. Il utilise la programmation orientée objet et des tests unitaires avec pytest.

## 2. Fonctionnalités

- Création de véhicules avec identifiant, vitesse et position.
- Déplacement des véhicules selon une durée exprimée en minutes.
- Création de routes et gestion des véhicules présents.
- Simulation pendant un nombre de tours défini.
- Vérification des paramètres invalides.
- Tests unitaires automatisés.

## 3. Prérequis

- Python 3.10 ou supérieur.
- pip.
- pytest pour exécuter les tests.

## 4. Installation

Cloner ou copier le projet, puis ouvrir un terminal dans son dossier racine.

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Sous Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer le package et ses dépendances de développement :

```bash
python -m pip install -e ".[dev]"
```

## 5. Exemple d'utilisation

```python
from simulateur import Vehicule, Route, Simulation

vehicule = Vehicule("V1", 60)
route = Route("Route A", 10)

route.ajouter_vehicule(vehicule)

simulation = Simulation([route])
simulation.lancer(n_tours=5, delta_t=1)

print("Position finale :", vehicule.position, "km")
print("Tours exécutés :", simulation.tour_actuel)
```

Résultat attendu :

```text
Position finale : 5.0 km
Tours exécutés : 5
```

## 6. Exécution des tests

Lancer tous les tests :

```bash
python -m pytest -v
```

Tester uniquement les véhicules :

```bash
python -m pytest tests/test_vehicule.py -v
```

Tester les routes :

```bash
python -m pytest tests/test_route.py -v
```

Tester la simulation :

```bash
python -m pytest tests/test_simulation.py -v
```

## 7. Organisation

- `simulateur/vehicule.py` : gestion des véhicules.
- `simulateur/route.py` : gestion des routes.
- `simulateur/simulation.py` : orchestration des tours.
- `tests/` : tests unitaires.
- `pyproject.toml` : configuration du package.

## 8. Limites

Cette version est une simulation simplifiée. Les véhicules ne changent pas automatiquement de route et restent associés à leur route initiale. Les intersections et la gestion des embouteillages ne sont pas implémentées.

## 9. Licence

Projet pédagogique réalisé dans le cadre d'un TP Python.
