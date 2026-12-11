import json
import os
import django
from django.db import models
from .models import AgentVirementBancaire
from .models import ListeAgent
from .models import ListeVeuve
from .models import VeuveVirementBancaire


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'RetraiteCivil.settings')  # Remplacez par votre projet
django.setup()



def importer_AgentVirementBancaire_json(chemin_fichier):
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for row in donnees["Sheet1"]: # Accède à la liste de dictionnaires sous la clé "Sheet1"
            AgentVirementBancaire.objects.create(
                numeroEnregistrement=row["N° Enregistrement"],
                numeroTitre=row["N° Titre"],
                nomPrenom=row["Nom et Prenom"],
                montantAnnuel=row["Montant Annuel"].replace(" ","").replace(u'\xa0', u''),
                montantTrimestriel=row["Montant Trimestriel"].replace(" ","").replace(u'\xa0', u''),
                netAPayer=row["Net à payer"].replace(" ","").replace(u'\xa0', u''),
                montantTotal=row["Montant Total"].replace(" ","").replace(u'\xa0', u''),
            )

importer_AgentVirementBancaire_json(r"D:\RetraiteCivil\retrait\caisseRetraite\ListeAgentsVirementBancaire.json")






def importer_ListeAgent_json(chemin_fichier):
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for row in donnees["Sheet1"]: # Accède à la liste de dictionnaires sous la clé "Sheet1"
            ListeAgent.objects.create(
                numeroEnregistrement=row["N° Enregistrement"],
                numeroTitre=row["N° Titre"],
                nomPrenom=row["Nom et Prenom"],
                montantAnnuel=row["Montant Annuel"].replace(" ","").replace(u'\xa0', u''),
                montantTrimestriel=row["Montant Trimestriel"].replace(" ","").replace(u'\xa0', u''),
                pto=row["PTO"].replace(" ","").replace(u'\xa0', u''),
                montantTotal=row["Montant Total"].replace(" ","").replace(u'\xa0', u''),
            )

importer_ListeAgent_json(r"D:\RetraiteCivil\retrait\caisseRetraite\Listedesagents.json")

""""


def importer_ListeVeuve_json(chemin_fichier):
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for row in donnees["Sheet1"]: # Accède à la liste de dictionnaires sous la clé "Sheet1"
            ListeVeuve.objects.create(
                numeroEnregistrement=row["N° Enregistrement"],
                numeroTitre=row["N° Titre"],
                nomPrenom=row("Nom et Prenom"),
                montantAnnuel=row["Montant Annuel"].replace(" ","").replace(u'\xa0', u''),
                montantTrimestriel=row["Montant Trimestriel"].replace(" ","").replace(u'\xa0', u''),
                pto=row["PTO"].replace(" ","").replace(u'\xa0', u''),
                montantTotal=row["Montant Total"].replace(" ","").replace(u'\xa0', u''),
            )


importer_ListeVeuve_json(r"D:\RetraiteCivil\retrait\caisseRetraite\Listedesveuves.json")
"""


def importer_VeuveVirementBancaire_json(chemin_fichier):
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        donnees = json.load(f)
        for row in donnees["Sheet1"]: # Accède à la liste de dictionnaires sous la clé "Sheet1"
            VeuveVirementBancaire.objects.create(
                numeroEnregistrement=row["N° Enregistrement"],
                numeroTitre=row["N° Titre"],
                nomPrenom=row["Nom et Prenom"],
                montantAnnuel=row["Montant Annuel"].replace(" ","").replace(u'\xa0', u''),
                montantTrimestriel=row["Montant Trimestriel"].replace(" ","").replace(u'\xa0', u''),
                pto=row["PTO"].replace(" ","").replace(u'\xa0', u''),
                se=row["SE"].replace(" ", "").replace(u'\xa0', u''),
                montantTotal=row["Montant Total"].replace(" ","").replace(u'\xa0', u''),
            )
importer_VeuveVirementBancaire_json(r"D:\RetraiteCivil\retrait\caisseRetraite\ListeVeuvesparVirementBancaire.json")

#print("Importation terminée avec succès !")
