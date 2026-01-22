from django.shortcuts import render
from rest_framework import generics 
from .models import Transaction
from .serializers import TransactionSerializers
from  rest_framework.generics import RetrieveUpdateDestroyAPIView

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator


# Class pour récupérer la liste des transaction et en créer
"""Création d'une vue transaction qui va herité de generics et ListCreateAPIview"""
""" désactivation csrf """
@method_decorator(csrf_exempt, name ='dispatch')
class TransactionListCreateView(generics.ListCreateAPIView):
    """ comment récupére la liste des transactions"""
    queryset = Transaction.objects.all()
    """précision de la class de serialisation permettant de transformer un object en json"""
    serializer_class =  TransactionSerializers

"""classe de récupération de la transaction"""

class TransactionRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """récupération de toutes les transactions"""
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializers
    lookup_field = 'id'
