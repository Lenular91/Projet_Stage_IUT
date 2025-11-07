from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, OffreStage, Candidature


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'user_type', 'is_staff']
    list_filter = ['user_type', 'is_staff', 'is_active']
    fieldsets = UserAdmin.fieldsets + (
        ('Type d\'utilisateur', {'fields': ('user_type',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Type d\'utilisateur', {'fields': ('user_type',)}),
    )


@admin.register(OffreStage)
class OffreStageAdmin(admin.ModelAdmin):
    list_display = ['titre', 'organisme', 'email_contact', 'etat', 'date_depot', 'nombre_candidatures']
    list_filter = ['etat', 'date_depot']
    search_fields = ['titre', 'organisme', 'detail']
    date_hierarchy = 'date_depot'
    readonly_fields = ['date_depot']
    
    fieldsets = (
        ('Informations de l\'organisme', {
            'fields': ('organisme', 'nom_contact', 'prenom_contact', 'email_contact')
        }),
        ('Informations du stage', {
            'fields': ('titre', 'detail')
        }),
        ('Métadonnées', {
            'fields': ('etat', 'date_depot')
        }),
    )


@admin.register(Candidature)
class CandidatureAdmin(admin.ModelAdmin):
    list_display = ['etudiant', 'offre', 'date_candidature']
    list_filter = ['date_candidature']
    search_fields = ['etudiant__username', 'offre__titre']
    date_hierarchy = 'date_candidature'
    readonly_fields = ['date_candidature']
