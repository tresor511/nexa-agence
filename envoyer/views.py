from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required


def accueil(request):
    return render(request, 'envoyer/accueil.html')

def inscription(request):

    if request.method == 'POST':
        formulaire = UserCreationForm(request.POST)

        if formulaire.is_valid():
            utilisateur = formulaire.save()
            login(request, utilisateur)
            return redirect('tableau_bord')

    else:
        formulaire = UserCreationForm()

    return render(request, 'envoyer/inscription.html', {
        'formulaire': formulaire
    })


def connexion(request):

    erreur = None

    if request.method == 'POST':
        identifiant = request.POST.get('username')
        mot_de_passe = request.POST.get('password')

        utilisateur = authenticate(
            request,
            username=identifiant,
            password=mot_de_passe
        )

        if utilisateur is not None:
            login(request, utilisateur)
            return redirect('tableau_bord')

        erreur = "Identifiant ou mot de passe incorrect."

    return render(request, 'envoyer/connexion.html', {
        'erreur': erreur
    })


@login_required
def deconnexion(request):
    logout(request)
    return redirect('accueil')


@login_required
def tableau_bord(request):

    if request.user.is_staff:
        return render(
            request,
            'envoyer/admin_dashboard.html'
        )

    return render(
        request,
        'envoyer/dashboard.html'
    )
def destinations(request):
    return render(request, 'envoyer/page.html', {
        'titre': 'Nos destinations',
        'description': 'Découvrez les destinations proposées par NEXA VOYAGES.'
    })


def voyages(request):
    return render(request, 'envoyer/page.html', {
        'titre': 'Nos voyages',
        'description': 'Découvrez nos offres de voyages et nos séjours.'
    })


def trajets(request):
    return render(request, 'envoyer/page.html', {
        'titre': 'Nos trajets',
        'description': 'Retrouvez les informations sur les trajets et les déplacements.'
    })


def conditions(request):
    return render(request, 'envoyer/page.html', {
        'titre': 'Conditions de voyage',
        'description': 'Consultez les conditions et les informations importantes avant votre départ.'
    })


def apropos(request):
    return render(request, 'envoyer/page.html', {
        'titre': 'À propos de NEXA VOYAGES',
        'description': 'Découvrez notre agence et notre manière de vous accompagner.'
    })


def contact(request):

    succes = None
    erreur = None

    if request.method == 'POST':

        nom = request.POST.get('nom')
        email = request.POST.get('email')
        sujet = request.POST.get('sujet')
        message = request.POST.get('message')

        contenu = (
            f"Nom : {nom}\n"
            f"Email : {email}\n\n"
            f"Message :\n{message}"
        )

        try:
            send_mail(
                sujet,
                contenu,
                settings.EMAIL_HOST_USER,
                ['tresorndong51@gmail.com'],
                fail_silently=False
            )

            succes = "Votre message a bien été envoyé !"

        except Exception:
            erreur = "Une erreur est survenue. Votre message n'a pas pu être envoyé."

    return render(request, 'envoyer/contact.html', {
        'succes': succes,
        'erreur': erreur
    })
