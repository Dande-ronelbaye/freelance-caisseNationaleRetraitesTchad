from django.contrib import admin
from django.utils.translation import gettext_lazy
from .models import AgentVirementBancaire
from .models import ListeAgent
from .models import ListeVeuve
from .models import VeuveVirementBancaire

admin.site.register(AgentVirementBancaire)
admin.site.register(ListeAgent)
admin.site.register(ListeVeuve)
admin.site.register(VeuveVirementBancaire)


admin.site.site_header = "Administration de la DB-CRCT"
admin.site.site_title = "Administration du site"
#admin.site.index_title = "Bienvenue dans le panneau d'administration"
