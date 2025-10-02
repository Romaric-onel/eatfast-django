from django.contrib import admin
from .models import Entree, Plat

# Register your models here.
@admin.register(Plat)
class PlatAdmin (admin.ModelAdmin):
    pass

@admin.register(Entree)
class EntreeAdmin(admin.ModelAdmin):
    pass