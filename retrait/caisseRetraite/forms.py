from django import forms
from .models import AgentVirementBancaire, ListeAgent, ListeVeuve, VeuveVirementBancaire

class AgentVirementBancaireForm(forms.ModelForm):
    class Meta:
        model = AgentVirementBancaire
        fields = ['numeroEnregistrement', 'numeroTitre', 'nomPrenom', 'montantAnnuel', 'montantTrimestriel']

class ListeAgentForm(forms.ModelForm):
    class Meta:
        model = ListeAgent
        fields = ['numeroEnregistrement', 'numeroTitre', 'nomPrenom', 'montantAnnuel', 'montantTrimestriel']

class ListeVeuveForm(forms.ModelForm):
    class Meta:
        model = ListeVeuve
        fields = ['numeroEnregistrement', 'numeroTitre', 'nomPrenom', 'montantAnnuel', 'montantTrimestriel']

class VeuveVirementBancaireForm(forms.ModelForm):
    class Meta:
        model = VeuveVirementBancaire
        fields = ['numeroEnregistrement', 'numeroTitre', 'nomPrenom', 'montantAnnuel', 'montantTrimestriel']