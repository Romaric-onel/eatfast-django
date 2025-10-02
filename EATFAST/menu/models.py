from django.db import models
from django.urls import reverse

# Create your models here.
class Plat(models.Model):
    nom = models.CharField(max_length=75)
    description = models.TextField(max_length=750)
    prix = models.IntegerField()
    vegan = models.BooleanField()
    disponible = models.BooleanField()
    commande = models.IntegerField()
    temps = models.TimeField()


    def __str__(self) -> str:
        return self.nom
    
    def get_absolute_url_for_detail(self):
        return reverse("", kwargs={"pk": self.pk})
    
    def get_absolute_url_for_delete(self):
        return reverse("", kwargs={"pk": self.pk})
    
    
    

class Entree(models.Model):
    nom = models.CharField(max_length=75)
    description = models.TextField(max_length=750)
    prix = models.IntegerField()
    vegan = models.BooleanField()
    disponible = models.BooleanField()
    commande = models.IntegerField()
    temps = models.TimeField()

    def __str__(self) -> str:
        return self.nom
    
    def get_absolute_url_for_detail(self):
        return reverse("", kwargs={"pk": self.pk})
    
    def get_absolute_url_for_delete(self):
        return reverse("", kwargs={"pk": self.pk})