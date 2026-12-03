from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('destinations/', views.destinations, name='destinations'),
    path('voyages/', views.voyages, name='voyages'),
    path('trajets/', views.trajets, name='trajets'),
    path('conditions/', views.conditions, name='conditions'),
    path('a-propos/', views.apropos, name='apropos'),
    path('contact/', views.contact, name='contact'),

    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('tableau-de-bord/', views.tableau_bord, name='tableau_bord'),
]
