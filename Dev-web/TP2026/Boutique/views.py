
from django.shortcuts import render, redirect, get_object_or_404
from datetime import date 
from .models import Client,Produit,Commande,Detail


#imports of TP5
from django.contrib.auth  import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from  .forms import RegisterForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.decorators import user_passes_test

from .forms import ClientForm, ProduitForm, CommandeForm, DetailForm


@login_required(login_url='/boutique/login/')
def liste_clients(request):
    data_clients=Client.objects.all()
    return render(request,'Boutique/clients.html',{'clients':data_clients})

@login_required(login_url='/boutique/login/')
def liste_produits(request):
    data_produits=Produit.objects.all()
    return render(request,'Boutique/produits.html',{'produits':data_produits})

@login_required(login_url='/boutique/login/')
def liste_commandes(request):
    data_commandes = Commande.objects.all()
    
    return render(request,'Boutique/commandes.html',{'commandes':data_commandes})

@login_required(login_url='/boutique/login/')
def liste_details(request):
    data_details=Detail.objects.all()
    return render(request,'Boutique/details.html',{'details':data_details})



def ajouter_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            # Création manuelle car c'est un forms.Form
            Client.objects.create(**form.cleaned_data)
            return redirect('clients')
    else:
        form = ClientForm()
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Ajouter un Client"})


#Modifier et supprimer client
@permission_required('Boutique.change_client', login_url='/boutique/login/')
def modifier_client(request, pk):
    client = get_object_or_404(Client, ncli=pk)
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            # Mise à jour manuelle pour un Form standard
            Client.objects.filter(ncli=pk).update(**form.cleaned_data)
            return redirect('clients')
    else:
        # On pré-remplit le formulaire avec les données actuelles
        form = ClientForm(initial={
            'ncli': client.ncli, 'nom': client.nom, 'adresse': client.adresse,
            'localite': client.localite, 'cat': client.cat, 'compte': client.compte
        })
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Modifier Client"})

@permission_required('Boutique.delete_client', login_url='/boutique/login/')
def supprimer_client(request, pk):
    client = get_object_or_404(Client, ncli=pk)
    if request.method == "POST":
        client.delete()
        return redirect('clients')
    return render(request, 'Boutique/delete_confirm.html', {'objet': client, 'type': "le client"})



def ajouter_produit(request):
    if request.method == "POST":
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save() # Sauvegarde automatique car c'est un ModelForm
            return redirect('produits')
    else:
        form = ProduitForm()
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Ajouter un Produit"})

#Modifier et supprimer produit
@permission_required('Boutique.change_produit', login_url='/boutique/login/')
def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, npro=pk)
    if request.method == "POST":
        # Pour un ModelForm, on passe l'instance à modifier
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Modifier Produit"})

@permission_required('Boutique.delete_produit', login_url='/boutique/login/')
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, npro=pk)
    if request.method == "POST":
        produit.delete()
        return redirect('produits')
    return render(request, 'Boutique/delete_confirm.html', {'objet': produit, 'type': "le produit"})




#Modifier et supprimer commande
def modifier_commande(request, pk):
    # 1. Récupérer la commande existante via sa clé primaire
    commande = get_object_or_404(Commande, ncom=int(pk))

    if request.method == "POST":
        # 2. Lier le formulaire aux données envoyées ET à l'instance existante
        form = CommandeForm(request.POST, instance=commande)
        if form.is_valid():
            form.save()
            return redirect('commandes')
    else:
        # 3. Afficher le formulaire pré-rempli
        form = CommandeForm(instance=commande)
    
    return render(request, 'Boutique/forms.html', {
        'form': form,
        'titre': f"Modifier la Commande n°{pk}"
    })

def supprimer_commande(request, pk):
    # 1. Récupérer la commande
    commande = get_object_or_404(Commande, ncom=int(pk))

    if request.method == "POST":
        # 2. Supprimer l'objet après confirmation
        commande.delete()
        return redirect('commandes')

    # 3. Afficher la page de confirmation (réutilisation du template delete_confirm.html)
    return render(request, 'Boutique/delete_confirm.html', {
        'objet': commande,
        'type':"la commande"
    })



#Modifier et supprimer detail
def modifier_detail(request, ncom, npro):
    # 1. On récupère le détail spécifique en utilisant les deux clés étrangères
    detail = get_object_or_404(Detail, commande_id=ncom, produit_id=npro)

    if request.method == "POST":
        form = DetailForm(request.POST, instance=detail)
        if form.is_valid():
            form.save()
            return redirect('details')
    else:
        form = DetailForm(instance=detail)

    return render(request, 'Boutique/forms.html', {
        'form': form,
        'titre': f"Modifier Ligne (Com: {ncom}, Prod: {npro})"
    })

def supprimer_detail(request, ncom, npro):
    # 1. On récupère la ligne de détail
    detail = get_object_or_404(Detail, commande_id=ncom, produit_id=npro)

    if request.method == "POST":
        detail.delete()
        return redirect('details')

    return render(request, 'Boutique/delete_confirm.html', {
        'objet': detail,
        'type': "cette ligne de commande"
    })












#TP5

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('clients')
    else:
        form = RegisterForm()
    return render(request, 'Boutique/auth/register.html', {'form': form})
    


def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('clients')
    else:
        form = AuthenticationForm()
    return render(request, 'Boutique/auth/login.html', {'form': form})

# Définir la condition d'accès
def est_administrateur(user):
    return user.groups.filter(name='Administrateur').exists() or user.is_superuser

# Appliquer la condition avec @user_passes_test
@user_passes_test(est_administrateur, login_url='/boutique/login/')
def tableau_bord_admin(request):
    # Statistiques visibles uniquement par les Administrateurs
    nb_clients = Client.objects.count()
    nb_produits = Produit.objects.count()
    nb_commandes = Commande.objects.count()
    nb_details = Detail.objects.count()
    
    return render(request, 'Boutique/admin_dashboard.html', {
        'nb_clients': nb_clients,
        'nb_produits': nb_produits,
        'nb_commandes': nb_commandes,
        'nb_details': nb_details,
    })       

def deconnexion (request):
    logout(request)
    return redirect('connexion') 
 