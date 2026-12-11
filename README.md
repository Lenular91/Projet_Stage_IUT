<div align="center">

# Plateforme de Gestion des Stages IUT

**Une application web pour déposer, valider et suivre les offres de stage d'un IUT.**

![Django 5](https://img.shields.io/badge/Django-5-092E20?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Bootstrap 5](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-4-FF6384?logo=chartdotjs&logoColor=white)

<img src="docs/images/accueil.webp" alt="Page d'accueil de la plateforme" width="900">

</div>

La plateforme réunit les trois acteurs d'un stage. Les entreprises déposent leurs
offres sans créer de compte, les responsables des stages les valident, et les
étudiants consultent les offres validées pour y candidater. Un administrateur suit
l'ensemble depuis un tableau de bord statistique.

## Fonctionnalités

| Rôle | Ce qu'il peut faire |
|---|---|
| **Entreprise** (sans compte) | Déposer une offre de stage via un formulaire. |
| **Étudiant** | Consulter et rechercher les offres validées, candidater, suivre ses candidatures. |
| **Responsable des stages** | Valider ou refuser les offres en attente, rechercher parmi toutes les offres. |
| **Administrateur** | Tableau de bord avec statistiques et graphiques, gestion de toutes les offres, y compris clôturées. |

<div align="center">
<img src="docs/images/offres.webp" alt="Offres de stage côté étudiant" width="900">
</div>

## Règles métier

1. Une offre déposée reste en attente jusqu'à sa validation par un responsable.
2. Seules les offres validées sont visibles par les étudiants.
3. Une offre accepte au maximum 5 candidatures, puis elle est clôturée automatiquement.
4. L'administrateur peut modifier l'état de n'importe quelle offre, même clôturée.

## Statistiques

Le tableau de bord administrateur présente le nombre d'offres par état (reçues,
validées, en attente, refusées, clôturées), le total des candidatures, la moyenne de
candidatures par étudiant, la répartition des offres par état et les candidatures
des 12 derniers mois.

<div align="center">
<img src="docs/images/tableau-de-bord.webp" alt="Tableau de bord administrateur" width="900">
</div>

## Lancer le projet

Prérequis : [Python](https://www.python.org) 3.10 ou plus.

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS
pip install -r requirements.txt
python manage.py migrate
python load_demo_data.py
python manage.py runserver
```

L'application s'ouvre sur http://127.0.0.1:8000.

Le script `load_demo_data.py` crée des offres, des candidatures et des comptes de
démonstration :

| Rôle | Identifiant | Mot de passe |
|---|---|---|
| Administrateur | `admin` | `admin123` |
| Responsable | `responsable` | `test1234` |
| Étudiants | `etudiant1` à `etudiant5` | `test1234` |

L'interface d'administration Django est disponible sur http://127.0.0.1:8000/admin/.

## Structure

```
├── stage_iut/         Configuration du projet Django
├── stages/            Application : modèles, vues, formulaires, routes
├── templates/         Pages HTML par rôle (étudiant, responsable, admin)
├── load_demo_data.py  Données de démonstration
└── requirements.txt   Dépendances Python
```

**Stack :** Python, Django 5, SQLite, Bootstrap 5, Bootstrap Icons, Chart.js.

Le guide d'installation détaillé est dans [INSTALLATION.md](INSTALLATION.md).

## Licence

Projet académique réalisé dans le cadre du BUT Informatique à l'IUT d'Orsay.
© 2025 Antoine Benjamin Pierrot.
