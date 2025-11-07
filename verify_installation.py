"""
Script de vérification de l'installation
Exécuter avec : python verify_installation.py
"""

import os
import sys

def check_file(path, description):
    """Vérifie qu'un fichier existe"""
    if os.path.exists(path):
        print(f"✅ {description}")
        return True
    else:
        print(f"❌ {description} - MANQUANT")
        return False

def check_directory(path, description):
    """Vérifie qu'un répertoire existe"""
    if os.path.isdir(path):
        print(f"✅ {description}")
        return True
    else:
        print(f"❌ {description} - MANQUANT")
        return False

def main():
    print("🔍 Vérification de l'installation du projet...\n")
    
    all_ok = True
    
    # Vérifier la structure de base
    print("📁 Structure de base:")
    all_ok &= check_file("manage.py", "manage.py")
    all_ok &= check_file("requirements.txt", "requirements.txt")
    all_ok &= check_file("README.md", "README.md")
    all_ok &= check_file("QUICK_START.md", "QUICK_START.md")
    all_ok &= check_file("setup_demo.py", "setup_demo.py")
    print()
    
    # Vérifier le projet Django
    print("🔧 Configuration Django:")
    all_ok &= check_directory("stage_iut", "Dossier stage_iut/")
    all_ok &= check_file("stage_iut/settings.py", "settings.py")
    all_ok &= check_file("stage_iut/urls.py", "urls.py")
    all_ok &= check_file("stage_iut/wsgi.py", "wsgi.py")
    print()
    
    # Vérifier l'application
    print("📦 Application stages:")
    all_ok &= check_directory("stages", "Dossier stages/")
    all_ok &= check_file("stages/models.py", "models.py")
    all_ok &= check_file("stages/views.py", "views.py")
    all_ok &= check_file("stages/forms.py", "forms.py")
    all_ok &= check_file("stages/urls.py", "urls.py")
    all_ok &= check_file("stages/admin.py", "admin.py")
    all_ok &= check_directory("stages/migrations", "Dossier migrations/")
    print()
    
    # Vérifier les templates
    print("🎨 Templates:")
    all_ok &= check_directory("templates", "Dossier templates/")
    all_ok &= check_file("templates/base.html", "base.html")
    all_ok &= check_directory("templates/stages", "Dossier templates/stages/")
    
    templates = [
        "home.html", "login.html", "register.html", "deposer_offre.html",
        "liste_offres_etudiants.html", "detail_offre_etudiant.html", "mes_candidatures.html",
        "liste_offres_responsable.html", "recherche_offres_responsable.html", "detail_offre_responsable.html",
        "dashboard_admin.html", "liste_offres_admin.html", "detail_offre_admin.html"
    ]
    
    for template in templates:
        all_ok &= check_file(f"templates/stages/{template}", f"  - {template}")
    print()
    
    # Vérifier les dépendances Python
    print("🐍 Vérification des dépendances Python:")
    try:
        import django
        print(f"✅ Django {django.get_version()} installé")
    except ImportError:
        print("❌ Django non installé - Exécutez: pip install -r requirements.txt")
        all_ok = False
    
    try:
        import PIL
        print(f"✅ Pillow installé")
    except ImportError:
        print("❌ Pillow non installé - Exécutez: pip install -r requirements.txt")
        all_ok = False
    print()
    
    # Résultat final
    print("=" * 60)
    if all_ok:
        print("✅ ✅ ✅ INSTALLATION COMPLÈTE ET CORRECTE ✅ ✅ ✅")
        print("\n📝 Prochaines étapes:")
        print("1. python manage.py makemigrations")
        print("2. python manage.py migrate")
        print("3. python manage.py createsuperuser")
        print("4. python manage.py shell < setup_demo.py  (optionnel)")
        print("5. python manage.py runserver")
        print("\n🌐 Puis accédez à : http://127.0.0.1:8000/")
    else:
        print("❌ ❌ ❌ INSTALLATION INCOMPLÈTE ❌ ❌ ❌")
        print("\nVeuillez vérifier les fichiers manquants ci-dessus.")
    print("=" * 60)

if __name__ == "__main__":
    main()
