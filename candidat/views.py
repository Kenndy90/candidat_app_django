from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Candidat, SecteurProgramme, GaleriePhoto
from .forms import ContactForm


def accueil(request):
    """Page d'accueil - présentation du candidat."""
    candidat = Candidat.objects.filter(actif=True).first()
    context = {
        'candidat': candidat,
        'page_active': 'accueil',
    }
    return render(request, 'candidat/accueil.html', context)


def programme(request):
    """Page du programme électoral."""
    candidat = Candidat.objects.filter(actif=True).first()
    secteurs = SecteurProgramme.objects.filter(actif=True).prefetch_related('engagements')
    context = {
        'candidat': candidat,
        'secteurs': secteurs,
        'page_active': 'programme',
    }
    return render(request, 'candidat/programme.html', context)


def galerie(request):
    """Page galerie photos."""
    candidat = Candidat.objects.filter(actif=True).first()
    photos = GaleriePhoto.objects.all()
    context = {
        'candidat': candidat,
        'photos': photos,
        'page_active': 'galerie',
    }
    return render(request, 'candidat/galerie.html', context)


def contact(request):
    """Page de contact avec formulaire."""
    candidat = Candidat.objects.filter(actif=True).first()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Votre message a bien été envoyé. Merci pour votre soutien !')
            return redirect('contact')
        else:
            messages.error(request, '❌ Veuillez corriger les erreurs dans le formulaire.')
    else:
        form = ContactForm()

    context = {
        'candidat': candidat,
        'form': form,
        'page_active': 'contact',
    }
    return render(request, 'candidat/contact.html', context)
