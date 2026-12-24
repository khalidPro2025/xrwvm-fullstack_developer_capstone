# Dealership Review Capstone

Projet pédagogique Django : pages À propos et Contact, authentification, inscription, concessionnaires, filtres par État, avis et administration.

## Démarrage (Python 3.11+)

```bash
python -m venv .venv
# Linux/macOS : source .venv/bin/activate
# Windows PowerShell : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/ ; admin : /admin/.

## Tests

```bash
python manage.py test
```

## Périmètre

Cette version est un **prototype Django autonome**, et non le fork officiel IBM. Elle ne comprend pas encore les services Express/MongoDB, React, IBM Cloud Code Engine ni le déploiement Kubernetes requis pour le projet complet. Les données de démonstration sont fictives. Ne pas utiliser les identifiants de test en production.

## Captures

Prendre des captures des pages À propos, Contact, liste, détails, inscription et tests pour constituer les preuves personnelles du laboratoire.
