from django.core.validators import RegexValidator
from django.db import models

class AgentVirementBancaire(models.Model):
    numeroEnregistrement = models.IntegerField(
        validators=[RegexValidator(regex='^\\d+$', message="L'enregistrement doit contenir uniquement des chiffres.")],)
    numeroTitre=models.CharField(null=True )
    nomPrenom = models.TextField(null=True)
    montantAnnuel = models.IntegerField(null=True)
    montantTrimestriel = models.IntegerField(null=True)
    netAPayer = models.IntegerField(null=True)
    montantTotal = models.IntegerField(null=True)
    numeroCompte = models.IntegerField(null=True)
    banque = models.TextField(null=True)

    def __str__(self):
        return self.nomPrenom


class ListeAgent(models.Model):

    numeroEnregistrement = models.IntegerField(default=0,
        validators=[ RegexValidator( regex='^\\d+$', message="L'enregistrement doit contenir uniquement des chiffres.")],)
    numeroTitre = models.CharField( null=True)
    nomPrenom = models.TextField(null=True)
    montantAnnuel = models.IntegerField( null=True)
    montantTrimestriel = models.IntegerField(null=True)
    pto = models.IntegerField(null=True)
    montantTotal = models.IntegerField(null=True)
    numeroTelephone = models.IntegerField(null=True)

    def __str__(self):
        return self.nomPrenom



class ListeVeuve(models.Model):

    numeroEnregistrement = models.IntegerField(default=0,
        validators=[ RegexValidator( regex='^\\d+$', message="L'enregistrement doit contenir uniquement des chiffres.")],)
    numeroTitre = models.CharField(null=True)
    nomPrenom = models.TextField(null=True)
    montantAnnuel = models.IntegerField(null=True)
    montantTrimestriel = models.IntegerField(null=True)
    pto = models.IntegerField(null=True)
    montantTotal = models.IntegerField(null=True)
    numeroTelephone = models.IntegerField(null=True)

    def __str__(self):
        return self.nomPrenom



class VeuveVirementBancaire(models.Model):

    numeroEnregistrement = models.IntegerField(null=False,
        validators=[ RegexValidator( regex='^\\d+$', message="L'enregistrement doit contenir uniquement des chiffres.")],)
    numeroTitre = models.CharField(null=True)
    nomPrenom = models.TextField(null=True)
    montantAnnuel = models.IntegerField(null=True)
    montantTrimestriel = models.IntegerField(null=True)
    pto = models.IntegerField(null=True)
    se = models.IntegerField(null=True)
    montantTotal = models.IntegerField(null=True)
    numeroCompte = models.IntegerField(null=True)
    banque = models.TextField(null=True)

    def __str__(self):
        return self.nomPrenom
