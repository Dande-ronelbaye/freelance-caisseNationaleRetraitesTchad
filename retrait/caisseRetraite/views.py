from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.contrib.auth.decorators import login_required
from django.contrib.admin.models import LogEntry
from django.contrib.contenttypes.models import ContentType
from .models import AgentVirementBancaire, ListeAgent, ListeVeuve, VeuveVirementBancaire
from django.shortcuts import render


def index(request):
    return render(request, 'index.html')  # La page d'accueil avec les boutons vers chaque tables


def agent_virement(request):
    query = request.GET.get('q', '').strip()  # Récupérer la requête et supprimer les espaces inutiles
    results = AgentVirementBancaire.objects.all()
    if query:
        query_condition = (
            Q(numeroEnregistrement__iexact=query) |
            Q(nomPrenom__icontains=query)  |
            Q(numeroTitre__iexact=query)
        )
        results = results.filter(query_condition).distinct('numeroEnregistrement', 'nomPrenom', 'numeroTitre').order_by('nomPrenom')
    paginator = Paginator(results, 15)
    page_number = request.GET.get('page')  # Récupérer le numéro de la page depuis l'URL
    results_page = paginator.get_page(page_number)  # Obtenir les objets paginés
    context = {'results': results_page, 'query': query}
    return render(request, 'agent_virement.html', context)


def liste_agent(request):
    query = request.GET.get('q', '').strip()  # Récupérer la requête de recherche
    results = ListeAgent.objects.all() # Récupérer tous les agents triés
    if query:
        query_condition = (
            Q(numeroEnregistrement__iexact=query) |
            Q(nomPrenom__icontains=query) |
            Q(numeroTitre__iexact=query)
        )
        results = results.filter(query_condition).distinct('numeroEnregistrement', 'nomPrenom', 'numeroTitre').order_by('nomPrenom')
    # Ajout de la pagination
    paginator = Paginator(results, 15)
    page_number = request.GET.get('page')  # Récupérer le numéro de la page depuis l'URL
    results_page = paginator.get_page(page_number)  # Obtenir les objets paginés
    context = {'results': results_page, 'query': query}
    return render(request, 'liste_agent.html', context)


def liste_veuve(request):
    query = request.GET.get('q', '').strip()  # Récupérer la requête et supprimer les espaces inutiles
    results = ListeVeuve.objects.all()
    if query:
        query_condition = (
            Q(numeroEnregistrement__iexact=query) |
            Q(nomPrenom__icontains=query)  |
            Q(numeroTitre__iexact=query)
        )
        results = results.filter(query_condition).distinct('numeroEnregistrement', 'nomPrenom', 'numeroTitre').order_by('nomPrenom')
    paginator = Paginator(results, 15)
    page_number = request.GET.get('page')  # Récupérer le numéro de la page depuis l'URL
    results_page = paginator.get_page(page_number)  # Obtenir les objets paginés
    context = {'results': results_page, 'query': query}
    return render(request, 'liste_veuve.html', context)



def veuve_virement_bancaire(request):
    query = request.GET.get('q', '').strip()  # Récupérer la requête et supprimer les espaces inutiles
    results = VeuveVirementBancaire.objects.all()
    if query:
        query_condition = (

            Q(numeroEnregistrement__iexact=query) |
            Q(nomPrenom__icontains=query) |
            Q(numeroTitre__iexact=query)
        )
        results = results.filter(query_condition).distinct('numeroEnregistrement', 'nomPrenom', 'numeroTitre').order_by('nomPrenom')
    paginator = Paginator(results, 15)
    page_number = request.GET.get('page')  # Récupérer le numéro de la page depuis l'URL
    results_page = paginator.get_page(page_number)  # Obtenir les objets paginés
    context = {'results': results_page, 'query': query}
    return render(request, 'veuve-virement-bancaire.html', context)



def export_agents_pdf(request):
    if request.method == 'POST':
        ids = request.POST.getlist('selected_ids')
        table = request.POST.get('source_table')  # agents, retraites, paiements, historiques

        if table == 'agents':
            objects = ListeAgent.objects.filter(id__in=ids)
            context_key = 'agents'
        elif table == 'agentsvirement':
            objects = AgentVirementBancaire.objects.filter(id__in=ids)
            context_key = 'agentsvirement'
        elif table == 'veuve':
            objects = ListeVeuve.objects.filter(id__in=ids)
            context_key = 'veuve'
        elif table == 'veuvevirement':
            objects = VeuveVirementBancaire.objects.filter(id__in=ids)
            context_key = 'veuvevirement'
        else:
            return HttpResponse('Table inconnue', status=400)

        # Nom du fichier
        filename = f"{table}_selectionnes.pdf"

        template = get_template('export_pdf_template.html')
        html = template.render({context_key: objects})

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse('Erreur lors de la génération du PDF')
        return response
    else:
        return HttpResponse("Méthode non autorisée", status=405)




