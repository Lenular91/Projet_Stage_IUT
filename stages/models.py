from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class CustomUser(AbstractUser):
    """Modèle utilisateur personnalisé avec types d'utilisateurs"""
    USER_TYPE_CHOICES = (
        ('etudiant', 'Étudiant'),
        ('responsable', 'Responsable des stages'),
        ('admin', 'Administrateur'),
    )
    
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
        default='etudiant',
        verbose_name='Type d\'utilisateur'
    )
    
    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"


class OffreStage(models.Model):
    """Modèle pour les offres de stage"""
    ETAT_CHOICES = (
        ('en_attente', 'En attente de validation'),
        ('validee', 'Validée'),
        ('refusee', 'Refusée'),
        ('cloturee', 'Clôturée'),
    )
    
    # Informations de l'organisme
    organisme = models.CharField(max_length=200, verbose_name='Organisme')
    nom_contact = models.CharField(max_length=100, verbose_name='Nom du contact')
    prenom_contact = models.CharField(max_length=100, verbose_name='Prénom du contact')
    email_contact = models.EmailField(verbose_name='Email du contact')
    
    # Informations sur le stage
    titre = models.CharField(max_length=200, verbose_name='Titre du stage')
    detail = models.TextField(verbose_name='Détail du stage')
    
    # Métadonnées
    date_depot = models.DateTimeField(default=timezone.now, verbose_name='Date de dépôt')
    etat = models.CharField(
        max_length=20,
        choices=ETAT_CHOICES,
        default='en_attente',
        verbose_name='État'
    )
    
    class Meta:
        verbose_name = 'Offre de stage'
        verbose_name_plural = 'Offres de stage'
        ordering = ['-date_depot']
    
    def __str__(self):
        return f"{self.titre} - {self.organisme}"
    
    def nombre_candidatures(self):
        """Retourne le nombre de candidatures pour cette offre"""
        return self.candidatures.count()
    
    def peut_candidater(self):
        """Vérifie si on peut encore candidater (moins de 5 candidatures)"""
        return self.nombre_candidatures() < 5 and self.etat == 'validee'


class Candidature(models.Model):
    """Modèle pour les candidatures des étudiants"""
    offre = models.ForeignKey(
        OffreStage,
        on_delete=models.CASCADE,
        related_name='candidatures',
        verbose_name='Offre de stage'
    )
    etudiant = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='candidatures',
        verbose_name='Étudiant'
    )
    date_candidature = models.DateTimeField(default=timezone.now, verbose_name='Date de candidature')
    
    class Meta:
        verbose_name = 'Candidature'
        verbose_name_plural = 'Candidatures'
        ordering = ['date_candidature']
        unique_together = ['offre', 'etudiant']
    
    def __str__(self):
        return f"{self.etudiant.username} - {self.offre.titre}"
    
    def save(self, *args, **kwargs):
        """Override save pour clôturer automatiquement l'offre si 5 candidatures"""
        super().save(*args, **kwargs)
        
        # Vérifier si l'offre doit être clôturée
        if self.offre.nombre_candidatures() >= 5 and self.offre.etat == 'validee':
            self.offre.etat = 'cloturee'
            self.offre.save()
