# Plateforme de Gestion des Stages IUT

Application web professionnelle de gestion des offres de stages pour l'IUT, développée avec Django, Bootstrap et Chart.js.

## 📋 Fonctionnalités

### 🏢 Entreprises
- Dépôt d'offres de stage sans authentification
- Formulaire simple et intuitif

### 👨‍🎓 Étudiants
- Consultation des offres validées
- Recherche d'offres
- Candidature aux offres (maximum 5 candidatures par offre)
- Suivi de leurs candidatures

### 👔 Responsables des stages
- Validation ou refus des offres en attente
- Recherche avancée sur toutes les offres
- Consultation détaillée des offres

### 🔧 Administrateurs
- Tableau de bord avec statistiques visuelles (Chart.js)
- Gestion complète de toutes les offres
- Modification de l'état des offres (même clôturées)
- Statistiques détaillées :
  - Nombre d'offres reçues
  - Nombre d'offres en cours
  - Candidatures par étudiant
  - Candidatures par mois (12 derniers mois)

## 🛠️ Technologies utilisées

- **Backend** : Django 4.2.7
- **Frontend** : Bootstrap 5.3.2
- **Graphiques** : Chart.js 4.4.0
- **Icônes** : Bootstrap Icons
- **Base de données** : SQLite (développement)

## 📦 Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Créer un environnement virtuel**
```bash
python -m venv venv
```

2. **Activer l'environnement virtuel**
- Windows :
```bash
venv\Scripts\activate
```
- Linux/Mac :
```bash
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Effectuer les migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Créer un superutilisateur (administrateur)**
```bash
python manage.py createsuperuser
```
Suivez les instructions pour créer votre compte administrateur.

6. **Créer des utilisateurs de test (optionnel)**
```bash
python manage.py shell
```
Puis dans le shell Python :
```python
from stages.models import CustomUser

# Créer un responsable
responsable = CustomUser.objects.create_user(
    username='responsable',
    password='test1234',
    email='responsable@iut.fr',
    user_type='responsable',
    first_name='Jean',
    last_name='Dupont'
)

# Créer un étudiant
etudiant = CustomUser.objects.create_user(
    username='etudiant',
    password='test1234',
    email='etudiant@iut.fr',
    user_type='etudiant',
    first_name='Marie',
    last_name='Martin'
)

exit()
```

7. **Lancer le serveur de développement**
```bash
python manage.py runserver
```

8. **Accéder à l'application**
Ouvrez votre navigateur et accédez à : `http://127.0.0.1:8000/`

## 👥 Comptes de test

Après avoir créé les utilisateurs de test :

| Type | Username | Mot de passe | Accès |
|------|----------|--------------|-------|
| Administrateur | (créé avec createsuperuser) | (votre mot de passe) | Tableau de bord admin |
| Responsable | responsable | test1234 | Validation des offres |
| Étudiant | etudiant | test1234 | Consultation et candidatures |

## 📁 Structure du projet

```
stage_iut/
├── stage_iut/              # Configuration du projet
│   ├── settings.py         # Paramètres Django
│   ├── urls.py             # URLs principales
│   └── wsgi.py
├── stages/                 # Application principale
│   ├── models.py           # Modèles de données
│   ├── views.py            # Vues et logique métier
│   ├── forms.py            # Formulaires
│   ├── urls.py             # URLs de l'application
│   └── admin.py            # Configuration admin Django
├── templates/              # Templates HTML
│   ├── base.html           # Template de base
│   └── stages/             # Templates de l'application
├── static/                 # Fichiers statiques
├── manage.py               # Script de gestion Django
└── requirements.txt        # Dépendances Python
```

## 🔐 Types d'utilisateurs

### Entreprise (sans compte)
- Peut déposer des offres de stage
- Aucune authentification requise

### Étudiant
- Doit créer un compte (inscription)
- Peut consulter les offres validées
- Peut candidater (max 5 candidatures par offre)
- Peut suivre ses candidatures

### Responsable des stages
- Compte créé par l'administrateur
- Valide ou refuse les offres en attente
- Recherche sur toutes les offres
- Consulte les détails des offres

### Administrateur
- Compte créé via `createsuperuser`
- Accès au tableau de bord avec statistiques
- Gestion complète des offres
- Peut modifier l'état de toutes les offres
- Accès à l'interface d'administration Django

## 📊 Règles métier

1. **Dépôt d'offre** : Les entreprises peuvent déposer des offres sans compte
2. **Validation** : Les offres sont en attente jusqu'à validation par un responsable
3. **Candidatures** : Maximum 5 candidatures par offre
4. **Clôture automatique** : Une offre est automatiquement clôturée après 5 candidatures
5. **Visibilité** : Seules les offres validées sont visibles aux étudiants
6. **Modification admin** : L'administrateur peut modifier l'état même des offres clôturées

## 🎨 Interface utilisateur

- Design moderne et responsive avec Bootstrap 5
- Navigation intuitive adaptée à chaque type d'utilisateur
- Tableaux de bord visuels avec Chart.js
- Messages de feedback pour chaque action
- Formulaires de recherche avancés

## 🔧 Administration Django

Accédez à l'interface d'administration Django : `http://127.0.0.1:8000/admin/`

Vous pouvez y gérer :
- Les utilisateurs
- Les offres de stage
- Les candidatures

## 📈 Statistiques disponibles (Admin)

- Nombre total d'offres reçues
- Nombre d'offres en cours (validées)
- Nombre d'offres en attente de validation
- Nombre d'offres refusées
- Nombre d'offres clôturées
- Total des candidatures
- Moyenne de candidatures par étudiant
- Graphique de répartition des offres par état
- Graphique des candidatures par mois (12 derniers mois)

## 🚀 Déploiement en production

Pour un déploiement en production :

1. Modifier `DEBUG = False` dans `settings.py`
2. Configurer `ALLOWED_HOSTS` avec votre domaine
3. Générer une nouvelle `SECRET_KEY`
4. Utiliser une base de données PostgreSQL ou MySQL
5. Configurer les fichiers statiques avec `collectstatic`
6. Utiliser un serveur WSGI (Gunicorn, uWSGI)
7. Configurer un serveur web (Nginx, Apache)

## 📝 Licence

Projet académique - IUT

## 👨‍💻 Support

Pour toute question ou problème, contactez l'équipe de développement.
