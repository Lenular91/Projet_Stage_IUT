from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.utils import timezone
from datetime import timedelta
import json
from .models import OffreStage, Candidature, CustomUser
from .forms import (
    OffreStageForm, RechercheOffreForm, CustomUserCreationForm,
    CustomAuthenticationForm, ChangerEtatForm
)


def home(request):
    """Page d'accueil"""
    context = {
        'total_offres': OffreStage.objects.count(),
        'offres_validees': OffreStage.objects.filter(etat='validee').count(),
        'offres_en_attente': OffreStage.objects.filter(etat='en_attente').count(),
    }
    return render(request, 'stages/home.html', context)


# ============= VUES POUR LES ENTREPRISES =============

def deposer_offre(request):
    """Déposer une offre de stage (sans authentification)"""
    if request.method == 'POST':
        form = OffreStageForm(request.POST)
        if form.is_valid():
            offre = form.save()
            messages.success(
                request,
                'Votre offre de stage a été déposée avec succès ! '
                'Elle sera examinée par un responsable avant d\'être publiée.'
            )
            return redirect('home')
    else:
        form = OffreStageForm()
    
    return render(request, 'stages/deposer_offre.html', {'form': form})


# ============= VUES POUR LES ÉTUDIANTS =============

@login_required
def liste_offres_etudiants(request):
    """Liste des offres validées pour les étudiants"""
    if request.user.user_type != 'etudiant':
        messages.error(request, 'Accès réservé aux étudiants.')
        return redirect('home')
    
    offres = OffreStage.objects.filter(etat='validee')
    
    # Recherche
    form = RechercheOffreForm(request.GET)
    if form.is_valid():
        query = form.cleaned_data.get('query')
        if query:
            offres = offres.filter(
                Q(titre__icontains=query) |
                Q(organisme__icontains=query) |
                Q(detail__icontains=query)
            )
    
    # Annoter avec le nombre de candidatures
    offres = offres.annotate(nb_candidatures=Count('candidatures'))
    
    # Vérifier si l'étudiant a déjà candidaté
    candidatures_etudiant = Candidature.objects.filter(
        etudiant=request.user
    ).values_list('offre_id', flat=True)
    
    context = {
        'offres': offres,
        'form': form,
        'candidatures_etudiant': candidatures_etudiant,
    }
    return render(request, 'stages/liste_offres_etudiants.html', context)


@login_required
def detail_offre_etudiant(request, pk):
    """Détail d'une offre pour un étudiant"""
    if request.user.user_type != 'etudiant':
        messages.error(request, 'Accès réservé aux étudiants.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk, etat='validee')
    a_candidate = Candidature.objects.filter(offre=offre, etudiant=request.user).exists()
    
    context = {
        'offre': offre,
        'a_candidate': a_candidate,
    }
    return render(request, 'stages/detail_offre_etudiant.html', context)


@login_required
def candidater(request, pk):
    """Candidater à une offre"""
    if request.user.user_type != 'etudiant':
        messages.error(request, 'Accès réservé aux étudiants.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk)
    
    # Vérifications
    if offre.etat != 'validee':
        messages.error(request, 'Cette offre n\'est pas disponible.')
        return redirect('liste_offres_etudiants')
    
    if not offre.peut_candidater():
        messages.error(request, 'Cette offre est complète (5 candidatures maximum).')
        return redirect('liste_offres_etudiants')
    
    if Candidature.objects.filter(offre=offre, etudiant=request.user).exists():
        messages.warning(request, 'Vous avez déjà candidaté à cette offre.')
        return redirect('liste_offres_etudiants')
    
    # Créer la candidature
    Candidature.objects.create(offre=offre, etudiant=request.user)
    messages.success(request, f'Votre candidature pour "{offre.titre}" a été enregistrée !')
    
    return redirect('liste_offres_etudiants')


@login_required
def mes_candidatures(request):
    """Liste des candidatures de l'étudiant"""
    if request.user.user_type != 'etudiant':
        messages.error(request, 'Accès réservé aux étudiants.')
        return redirect('home')
    
    candidatures = Candidature.objects.filter(etudiant=request.user).select_related('offre')
    
    context = {
        'candidatures': candidatures,
    }
    return render(request, 'stages/mes_candidatures.html', context)


# ============= VUES POUR LES RESPONSABLES =============

@login_required
def liste_offres_responsable(request):
    """Liste des offres en attente pour les responsables"""
    if request.user.user_type != 'responsable':
        messages.error(request, 'Accès réservé aux responsables des stages.')
        return redirect('home')
    
    offres = OffreStage.objects.filter(etat='en_attente')
    
    # Recherche
    form = RechercheOffreForm(request.GET)
    if form.is_valid():
        query = form.cleaned_data.get('query')
        if query:
            offres = offres.filter(
                Q(titre__icontains=query) |
                Q(organisme__icontains=query) |
                Q(detail__icontains=query)
            )
    
    context = {
        'offres': offres,
        'form': form,
    }
    return render(request, 'stages/liste_offres_responsable.html', context)


@login_required
def recherche_offres_responsable(request):
    """Recherche sur toutes les offres pour les responsables"""
    if request.user.user_type != 'responsable':
        messages.error(request, 'Accès réservé aux responsables des stages.')
        return redirect('home')
    
    offres = OffreStage.objects.all()
    
    # Recherche
    form = RechercheOffreForm(request.GET)
    if form.is_valid():
        query = form.cleaned_data.get('query')
        etat = form.cleaned_data.get('etat')
        
        if query:
            offres = offres.filter(
                Q(titre__icontains=query) |
                Q(organisme__icontains=query) |
                Q(detail__icontains=query)
            )
        
        if etat:
            offres = offres.filter(etat=etat)
    
    context = {
        'offres': offres,
        'form': form,
    }
    return render(request, 'stages/recherche_offres_responsable.html', context)


@login_required
def detail_offre_responsable(request, pk):
    """Détail d'une offre pour un responsable"""
    if request.user.user_type != 'responsable':
        messages.error(request, 'Accès réservé aux responsables des stages.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk)
    
    context = {
        'offre': offre,
    }
    return render(request, 'stages/detail_offre_responsable.html', context)


@login_required
def valider_offre(request, pk):
    """Valider une offre"""
    if request.user.user_type != 'responsable':
        messages.error(request, 'Accès réservé aux responsables des stages.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk)
    offre.etat = 'validee'
    offre.save()
    
    messages.success(request, f'L\'offre "{offre.titre}" a été validée.')
    return redirect('liste_offres_responsable')


@login_required
def refuser_offre(request, pk):
    """Refuser une offre"""
    if request.user.user_type != 'responsable':
        messages.error(request, 'Accès réservé aux responsables des stages.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk)
    offre.etat = 'refusee'
    offre.save()
    
    messages.warning(request, f'L\'offre "{offre.titre}" a été refusée.')
    return redirect('liste_offres_responsable')


# ============= VUES POUR LES ADMINISTRATEURS =============

@login_required
def dashboard_admin(request):
    """Tableau de bord administrateur avec statistiques"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès réservé aux administrateurs.')
        return redirect('home')
    
    # Statistiques générales
    total_offres = OffreStage.objects.count()
    offres_en_cours = OffreStage.objects.filter(etat='validee').count()
    offres_en_attente = OffreStage.objects.filter(etat='en_attente').count()
    offres_refusees = OffreStage.objects.filter(etat='refusee').count()
    offres_cloturees = OffreStage.objects.filter(etat='cloturee').count()
    
    total_candidatures = Candidature.objects.count()
    total_etudiants = CustomUser.objects.filter(user_type='etudiant').count()
    
    # Candidatures par étudiant (moyenne)
    if total_etudiants > 0:
        candidatures_par_etudiant = total_candidatures / total_etudiants
    else:
        candidatures_par_etudiant = 0
    
    # Candidatures par mois (12 derniers mois)
    today = timezone.now()
    candidatures_par_mois = []
    labels_mois = []
    
    for i in range(11, -1, -1):
        date_debut = today - timedelta(days=30 * (i + 1))
        date_fin = today - timedelta(days=30 * i)
        
        count = Candidature.objects.filter(
            date_candidature__gte=date_debut,
            date_candidature__lt=date_fin
        ).count()
        
        candidatures_par_mois.append(count)
        labels_mois.append(date_debut.strftime('%b %Y'))
    
    # Offres par état (pour graphique)
    offres_par_etat_labels = ['En attente', 'Validées', 'Refusées', 'Clôturées']
    offres_par_etat_data = [offres_en_attente, offres_en_cours, offres_refusees, offres_cloturees]
    
    context = {
        'total_offres': total_offres,
        'offres_en_cours': offres_en_cours,
        'offres_en_attente': offres_en_attente,
        'offres_refusees': offres_refusees,
        'offres_cloturees': offres_cloturees,
        'total_candidatures': total_candidatures,
        'total_etudiants': total_etudiants,
        'candidatures_par_etudiant': round(candidatures_par_etudiant, 2),
        'candidatures_par_mois': json.dumps(candidatures_par_mois),
        'labels_mois': json.dumps(labels_mois),
        'offres_par_etat_labels': json.dumps(offres_par_etat_labels),
        'offres_par_etat_data': json.dumps(offres_par_etat_data),
    }
    
    return render(request, 'stages/dashboard_admin.html', context)


@login_required
def liste_offres_admin(request):
    """Liste de toutes les offres pour l'admin"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès réservé aux administrateurs.')
        return redirect('home')
    
    offres = OffreStage.objects.all()
    
    # Recherche
    form = RechercheOffreForm(request.GET)
    if form.is_valid():
        query = form.cleaned_data.get('query')
        etat = form.cleaned_data.get('etat')
        
        if query:
            offres = offres.filter(
                Q(titre__icontains=query) |
                Q(organisme__icontains=query) |
                Q(detail__icontains=query)
            )
        
        if etat:
            offres = offres.filter(etat=etat)
    
    offres = offres.annotate(nb_candidatures=Count('candidatures'))
    
    context = {
        'offres': offres,
        'form': form,
    }
    return render(request, 'stages/liste_offres_admin.html', context)


@login_required
def detail_offre_admin(request, pk):
    """Détail d'une offre pour l'admin avec possibilité de changer l'état"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès réservé aux administrateurs.')
        return redirect('home')
    
    offre = get_object_or_404(OffreStage, pk=pk)
    
    if request.method == 'POST':
        form = ChangerEtatForm(request.POST, instance=offre)
        if form.is_valid():
            form.save()
            messages.success(request, 'L\'état de l\'offre a été modifié.')
            return redirect('detail_offre_admin', pk=pk)
    else:
        form = ChangerEtatForm(instance=offre)
    
    candidatures = offre.candidatures.all().select_related('etudiant')
    
    context = {
        'offre': offre,
        'form': form,
        'candidatures': candidatures,
    }
    return render(request, 'stages/detail_offre_admin.html', context)


# ============= VUES D'AUTHENTIFICATION =============

def register(request):
    """Inscription d'un étudiant"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.user_type = 'etudiant'
            user.save()
            login(request, user)
            messages.success(request, 'Votre compte a été créé avec succès !')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'stages/register.html', {'form': form})


def user_login(request):
    """Connexion"""
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenue {user.username} !')
                
                # Redirection selon le type d'utilisateur
                if user.user_type == 'etudiant':
                    return redirect('liste_offres_etudiants')
                elif user.user_type == 'responsable':
                    return redirect('liste_offres_responsable')
                elif user.user_type == 'admin':
                    return redirect('dashboard_admin')
                else:
                    return redirect('home')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'stages/login.html', {'form': form})


def user_logout(request):
    """Déconnexion"""
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('home')
