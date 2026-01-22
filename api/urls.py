from django.contrib import admin
from django.urls import path 
from .import views 

""" chemin ou appel  vers Views """
urlpatterns = [
   path('transactions/', views.TransactionListCreateView.as_view(), name = 'Transaction-views'),
   path('transactions/<uuid:id>/', views.TransactionRetrieveUpdateDestroyView.as_view()),
]