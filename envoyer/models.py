from django.db import models
from django.contrib.auth.models import User


class Message(models.Model):

    expediteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='messages_envoyes'
    )

    destinataire = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='messages_recus'
    )

    sujet = models.CharField(max_length=200)

    contenu = models.TextField()

    date_envoi = models.DateTimeField(auto_now_add=True)

    lu = models.BooleanField(default=False)

    def __str__(self):
        return self.sujet


class Fichier(models.Model):

    proprietaire = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    nom = models.CharField(max_length=200)

    fichier = models.FileField(upload_to='fichiers/')

    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom
