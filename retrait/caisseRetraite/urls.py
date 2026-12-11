from django.template.defaultfilters import urlize
from django.urls import path
from . import views
from .views import agent_virement, liste_agent, liste_veuve, veuve_virement_bancaire, export_agents_pdf

app_name = "caisseRetraite"

urlpatterns = [
    path("", views.index, name= "index"),
    path('caisseRetraite/agentvirement/', agent_virement, name='agentvirement'),
    path('caisseRetraite/listeagent/', liste_agent, name='listeagent'),
    path('caisseRetraite/listeveuve/', liste_veuve, name='listeveuve'),
    path('caisseRetraite/veuvevirementbancaire/', veuve_virement_bancaire,name='veuvevirementbancaire'),
    path('caisseRetraite/exportagentspdf/', export_agents_pdf, name='exportagentspdf'),
]
