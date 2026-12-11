import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stage_iut.settings')
django.setup()

from django.contrib.auth import get_user_model
from stages.models import OffreStage, Candidature
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

print("🚀 Création des utilisateurs de démonstration...")

# Créer un administrateur (user_type 'admin' requis pour le tableau de bord)
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        password='admin123',
        email='admin@iut.fr',
        user_type='admin'
    )
    print("✅ Administrateur créé : admin / admin123")
else:
    print("ℹ️  Administrateur existe déjà")

# Créer un responsable
if not User.objects.filter(username='responsable').exists():
    responsable = User.objects.create_user(
        username='responsable',
        password='test1234',
        email='responsable@iut.fr',
        user_type='responsable',
        first_name='Jean',
        last_name='Dupont'
    )
    print("✅ Responsable créé : responsable / test1234")
else:
    print("ℹ️  Responsable existe déjà")

# Créer des étudiants
etudiants_data = [
    ('etudiant1', 'Marie', 'Martin'),
    ('etudiant2', 'Pierre', 'Durand'),
    ('etudiant3', 'Sophie', 'Bernard'),
    ('etudiant4', 'Lucas', 'Petit'),
    ('etudiant5', 'Emma', 'Robert'),
]

for username, prenom, nom in etudiants_data:
    if not User.objects.filter(username=username).exists():
        User.objects.create_user(
            username=username,
            password='test1234',
            email=f'{username}@iut.fr',
            user_type='etudiant',
            first_name=prenom,
            last_name=nom
        )
        print(f"✅ Étudiant créé : {username} / test1234")
    else:
        print(f"ℹ️  {username} existe déjà")

print("\n📝 Création des offres de stage de démonstration...")

offres_data = [
    {
        'organisme': 'TechCorp Solutions',
        'nom_contact': 'Dubois',
        'prenom_contact': 'François',
        'email_contact': 'f.dubois@techcorp.fr',
        'titre': 'Stage Développement Web Full-Stack',
        'detail': '''Nous recherchons un stagiaire motivé pour rejoindre notre équipe de développement.

Missions :
- Développement d'applications web avec React et Django
- Participation aux réunions d'équipe
- Tests et débogage
- Documentation technique

Compétences requises :
- Python, JavaScript
- Bases de données SQL
- Git

Durée : 3 mois
Localisation : Paris''',
        'etat': 'validee',
        'date_depot': timezone.now() - timedelta(days=10)
    },
    {
        'organisme': 'DataScience Analytics',
        'nom_contact': 'Laurent',
        'prenom_contact': 'Sophie',
        'email_contact': 's.laurent@datasci.fr',
        'titre': 'Stage Data Analyst',
        'detail': '''Stage en analyse de données et visualisation.

Missions :
- Analyse de données clients
- Création de tableaux de bord
- Reporting mensuel
- Utilisation de Python et SQL

Profil recherché :
- Étudiant en informatique ou statistiques
- Connaissance de Python (pandas, matplotlib)
- Anglais technique

Durée : 4 mois
Rémunération : Gratification légale''',
        'etat': 'validee',
        'date_depot': timezone.now() - timedelta(days=8)
    },
    {
        'organisme': 'Mobile Apps Inc',
        'nom_contact': 'Garcia',
        'prenom_contact': 'Marc',
        'email_contact': 'm.garcia@mobileapps.com',
        'titre': 'Stage Développement Mobile Android',
        'detail': '''Rejoignez notre équipe mobile pour développer des applications innovantes.

Missions :
- Développement d'applications Android en Kotlin
- Intégration d'APIs REST
- Tests unitaires et d'intégration
- Optimisation des performances

Compétences :
- Kotlin/Java
- Android Studio
- Git/GitHub

Durée : 3-4 mois
Localisation : Lyon''',
        'etat': 'validee',
        'date_depot': timezone.now() - timedelta(days=5)
    },
    {
        'organisme': 'SecureNet Systems',
        'nom_contact': 'Moreau',
        'prenom_contact': 'Julie',
        'email_contact': 'j.moreau@securenet.fr',
        'titre': 'Stage Cybersécurité',
        'detail': '''Stage en sécurité informatique et tests d'intrusion.

Missions :
- Audit de sécurité
- Tests de pénétration
- Veille technologique
- Rédaction de rapports

Profil :
- Connaissances en réseaux et systèmes
- Intérêt pour la sécurité informatique
- Rigueur et confidentialité

Durée : 3 mois
Localisation : Toulouse''',
        'etat': 'en_attente',
        'date_depot': timezone.now() - timedelta(days=2)
    },
    {
        'organisme': 'CloudTech Services',
        'nom_contact': 'Leroy',
        'prenom_contact': 'Thomas',
        'email_contact': 't.leroy@cloudtech.fr',
        'titre': 'Stage DevOps / Cloud',
        'detail': '''Stage en infrastructure cloud et DevOps.

Missions :
- Déploiement d'applications sur AWS/Azure
- Automatisation avec Terraform
- CI/CD avec GitLab
- Monitoring et logging

Compétences :
- Linux
- Docker/Kubernetes
- Scripts Bash/Python

Durée : 4 mois
Localisation : Nantes''',
        'etat': 'en_attente',
        'date_depot': timezone.now() - timedelta(days=1)
    },
]

for offre_data in offres_data:
    if not OffreStage.objects.filter(titre=offre_data['titre']).exists():
        OffreStage.objects.create(**offre_data)
        print(f"✅ Offre créée : {offre_data['titre']}")
    else:
        print(f"ℹ️  Offre existe déjà : {offre_data['titre']}")

print("\n🎯 Création de quelques candidatures...")

# Récupérer les offres validées et les étudiants
offres_validees = OffreStage.objects.filter(etat='validee')
etudiants = User.objects.filter(user_type='etudiant')

if offres_validees.exists() and etudiants.exists():
    # Première offre : 3 candidatures
    offre1 = offres_validees.first()
    for i, etudiant in enumerate(etudiants[:3]):
        if not Candidature.objects.filter(offre=offre1, etudiant=etudiant).exists():
            Candidature.objects.create(
                offre=offre1,
                etudiant=etudiant,
                date_candidature=timezone.now() - timedelta(days=5-i)
            )
            print(f"✅ Candidature : {etudiant.username} -> {offre1.titre}")

    # Deuxième offre : 1 candidature
    if offres_validees.count() > 1:
        offre2 = offres_validees[1]
        etudiant = etudiants.first()
        if not Candidature.objects.filter(offre=offre2, etudiant=etudiant).exists():
            Candidature.objects.create(
                offre=offre2,
                etudiant=etudiant,
                date_candidature=timezone.now() - timedelta(days=3)
            )
            print(f"✅ Candidature : {etudiant.username} -> {offre2.titre}")

print("\n✨ Configuration terminée !")
print("\n📊 Résumé :")
print(f"   - Utilisateurs : {User.objects.count()}")
print(f"   - Offres : {OffreStage.objects.count()}")
print(f"   - Candidatures : {Candidature.objects.count()}")
print("\n🔐 Comptes créés :")
print("   - Admin : admin / admin123")
print("   - Responsable : responsable / test1234")
print("   - Étudiants : etudiant1, etudiant2, etudiant3, etudiant4, etudiant5 / test1234")
