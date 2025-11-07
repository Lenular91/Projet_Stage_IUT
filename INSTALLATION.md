# 🚀 Guide d'Installation - Plateforme de Gestion des Stages IUT

## 📋 Prérequis

- **Python 3.8+** installé sur votre machine
- **Git** installé
- Connexion Internet (pour télécharger les dépendances)

---

## ⚡ Installation Rapide (5 minutes)

### 1️⃣ Cloner le projet

```bash
git clone https://gitlab.com/votre-username/offre-stage-site.git
cd offre-stage-site
```

### 2️⃣ Créer et activer l'environnement virtuel

**Windows :**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac :**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4️⃣ Créer la base de données

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Créer un compte administrateur

```bash
python manage.py createsuperuser
```

Suivez les instructions et notez bien vos identifiants !

### 6️⃣ (Optionnel) Charger les données de démonstration

```bash
python load_demo_data.py
```

Cela créera :
- 1 responsable : `responsable` / `test1234`
- 5 étudiants : `etudiant1` à `etudiant5` / `test1234`
- 5 offres de stage (3 validées, 2 en attente)
- 4 candidatures

### 7️⃣ Lancer le serveur

```bash
python manage.py runserver
```

### 8️⃣ Accéder à l'application

Ouvrez votre navigateur : **http://127.0.0.1:8000/**

---

## 🔐 Comptes de Test

Si vous avez chargé les données de démo :

| Type | Username | Mot de passe | Accès |
|------|----------|--------------|-------|
| Admin | *(créé à l'étape 5)* | *(votre mot de passe)* | Tableau de bord + stats |
| Responsable | `responsable` | `test1234` | Validation des offres |
| Étudiant | `etudiant1` à `etudiant5` | `test1234` | Candidatures |

---

## 🎯 Fonctionnalités à Tester

### ✅ En tant qu'Entreprise (sans compte)
1. Page d'accueil → **"Déposer une offre"**
2. Remplir le formulaire et soumettre

### ✅ En tant que Responsable
1. Se connecter avec `responsable` / `test1234`
2. Valider ou refuser les offres en attente
3. Rechercher des offres

### ✅ En tant qu'Étudiant
1. Se connecter avec `etudiant1` / `test1234`
2. Consulter les offres validées
3. Candidater à une offre
4. Voir "Mes candidatures"

### ✅ En tant qu'Administrateur
1. Se connecter avec votre compte superuser
2. Accéder au **Tableau de bord**
3. Voir les statistiques et graphiques Chart.js
4. Gérer toutes les offres

---

## 🛠️ Commandes Utiles

### Créer un nouvel utilisateur
```bash
python manage.py createsuperuser
```

### Réinitialiser la base de données
```bash
# Supprimer la base
rm db.sqlite3  # Linux/Mac
del db.sqlite3  # Windows

# Recréer
python manage.py migrate
python load_demo_data.py
```

### Collecter les fichiers statiques (pour production)
```bash
python manage.py collectstatic
```

---

## 🐛 Résolution de Problèmes

### Erreur : "No module named 'django'"
**Solution :**
```bash
# Vérifiez que l'environnement virtuel est activé
# Vous devriez voir (venv) au début de votre ligne de commande

# Réinstallez les dépendances
pip install -r requirements.txt
```

### Erreur : "Table doesn't exist"
**Solution :**
```bash
python manage.py makemigrations
python manage.py migrate
```

### Le serveur ne démarre pas (port occupé)
**Solution :**
```bash
# Utilisez un autre port
python manage.py runserver 8001
```

### Les graphiques ne s'affichent pas
**Cause :** Pas de connexion Internet (Bootstrap et Chart.js chargés via CDN)  
**Solution :** Vérifiez votre connexion Internet

---

## 📱 URLs Importantes

- **Application principale** : http://127.0.0.1:8000/
- **Admin Django** : http://127.0.0.1:8000/django-admin/
- **Tableau de bord admin** : http://127.0.0.1:8000/admin/dashboard/

---

## 🚀 Déploiement en Production

### Checklist avant déploiement

1. **Modifier `settings.py` :**
```python
DEBUG = False
ALLOWED_HOSTS = ['votredomaine.com', 'www.votredomaine.com']
SECRET_KEY = 'nouvelle-clé-secrète-générée-aléatoirement'
```

2. **Utiliser une vraie base de données** (PostgreSQL recommandé)

3. **Collecter les fichiers statiques :**
```bash
python manage.py collectstatic
```

4. **Utiliser un serveur WSGI** (Gunicorn + Nginx recommandé)

5. **Configurer HTTPS** (Let's Encrypt)

---

## 📚 Structure du Projet

```
offre-stage-site/
├── manage.py                 # Script de gestion Django
├── requirements.txt          # Dépendances Python
├── load_demo_data.py        # Script de données de démo
├── stage_iut/               # Configuration Django
│   ├── settings.py          # Paramètres
│   ├── urls.py              # Routes principales
│   └── wsgi.py              # Configuration WSGI
├── stages/                  # Application principale
│   ├── models.py            # Modèles de données
│   ├── views.py             # Vues
│   ├── forms.py             # Formulaires
│   ├── urls.py              # Routes de l'app
│   └── admin.py             # Configuration admin
└── templates/               # Templates HTML
    ├── base.html            # Template de base
    └── stages/              # Templates de l'app
```

---

## 💡 Support

Pour toute question ou problème :
1. Vérifiez la section **Résolution de Problèmes** ci-dessus
2. Consultez la [documentation Django](https://docs.djangoproject.com/)
3. Ouvrez une issue sur GitLab

---

## ✅ Installation Réussie !

Si vous voyez la page d'accueil sur http://127.0.0.1:8000/, **félicitations** ! 🎉

L'application est prête à être utilisée.
