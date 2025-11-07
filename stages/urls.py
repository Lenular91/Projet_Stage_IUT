from django.urls import path
from . import views

urlpatterns = [
    # Page d'accueil
    path('', views.home, name='home'),
    
    # Entreprises
    path('deposer-offre/', views.deposer_offre, name='deposer_offre'),
    
    # Étudiants
    path('etudiants/offres/', views.liste_offres_etudiants, name='liste_offres_etudiants'),
    path('etudiants/offres/<int:pk>/', views.detail_offre_etudiant, name='detail_offre_etudiant'),
    path('etudiants/candidater/<int:pk>/', views.candidater, name='candidater'),
    path('etudiants/mes-candidatures/', views.mes_candidatures, name='mes_candidatures'),
    
    # Responsables
    path('responsables/offres/', views.liste_offres_responsable, name='liste_offres_responsable'),
    path('responsables/recherche/', views.recherche_offres_responsable, name='recherche_offres_responsable'),
    path('responsables/offres/<int:pk>/', views.detail_offre_responsable, name='detail_offre_responsable'),
    path('responsables/valider/<int:pk>/', views.valider_offre, name='valider_offre'),
    path('responsables/refuser/<int:pk>/', views.refuser_offre, name='refuser_offre'),
    
    # Administrateurs
    path('admin/dashboard/', views.dashboard_admin, name='dashboard_admin'),
    path('admin/offres/', views.liste_offres_admin, name='liste_offres_admin'),
    path('admin/offres/<int:pk>/', views.detail_offre_admin, name='detail_offre_admin'),
    
    # Authentification
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
