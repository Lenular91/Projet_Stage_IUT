from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import OffreStage, CustomUser, Candidature


class OffreStageForm(forms.ModelForm):
    """Formulaire pour déposer une offre de stage (entreprises)"""
    
    class Meta:
        model = OffreStage
        fields = ['organisme', 'nom_contact', 'prenom_contact', 'email_contact', 'titre', 'detail']
        widgets = {
            'organisme': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'organisme'
            }),
            'nom_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom'
            }),
            'prenom_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénom'
            }),
            'email_contact': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@exemple.com'
            }),
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre du stage'
            }),
            'detail': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Description détaillée du stage, missions, compétences requises...'
            }),
        }


class RechercheOffreForm(forms.Form):
    """Formulaire de recherche d'offres"""
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Rechercher par titre, organisme, détail...'
        }),
        label='Recherche'
    )
    etat = forms.ChoiceField(
        required=False,
        choices=[('', 'Tous les états')] + list(OffreStage.ETAT_CHOICES),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='État'
    )


class CustomUserCreationForm(UserCreationForm):
    """Formulaire d'inscription pour les étudiants"""
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


class CustomAuthenticationForm(AuthenticationForm):
    """Formulaire de connexion personnalisé"""
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nom d\'utilisateur'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mot de passe'
        })
    )


class ChangerEtatForm(forms.ModelForm):
    """Formulaire pour changer l'état d'une offre (responsables et admin)"""
    
    class Meta:
        model = OffreStage
        fields = ['etat']
        widgets = {
            'etat': forms.Select(attrs={'class': 'form-select'})
        }
