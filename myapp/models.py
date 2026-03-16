from django.db import models

# Create your models here.
class Feature(models.Model):
    # L'id est généré automatiquement par Django, pas besoin de l'écrire
    name = models.CharField(max_length=100)
    details = models.CharField(max_length=100)