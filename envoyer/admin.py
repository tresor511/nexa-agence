from django.contrib import admin
from .models import Message, Fichier


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = (
        'sujet',
        'expediteur',
        'destinataire',
        'date_envoi',
        'lu'
    )

    list_filter = ('lu', 'date_envoi')
    search_fields = ('sujet', 'contenu')


@admin.register(Fichier)
class FichierAdmin(admin.ModelAdmin):
    list_display = (
        'nom',
        'proprietaire',
        'date_creation'
    )
