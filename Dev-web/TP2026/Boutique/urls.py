from django.urls import path
from . import views

urlpatterns = [
    
    
    path('clients/', views.liste_clients, name='clients'),  
    path('produits/', views.liste_produits, name='produits'),
    path('commandes/', views.liste_commandes, name='commandes'),
    path('details/', views.liste_details, name='details'),

    
    path('client/ajouter/', views.ajouter_client, name='ajouter_client'),
    path('client/modifier/<str:pk>/', views.modifier_client, name='modifier_client'),
    path('client/supprimer/<str:pk>/', views.supprimer_client, name='supprimer_client'),

    
    path('produit/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('produit/modifier/<str:pk>/', views.modifier_produit, name='modifier_produit'),
    path('produit/supprimer/<str:pk>/', views.supprimer_produit, name='supprimer_produit'),


#TP5
    path('register/',views.register,name='register'),
    path('login/',views.connexion,name='connexion'),
    path('logout/',views.deconnexion,name='deconnexion'),
    path('admin-dashboard/', views.tableau_bord_admin, name='tableau_bord_admin'),



]