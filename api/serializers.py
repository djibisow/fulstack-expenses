from  rest_framework import serializers
from  .models import Transaction 
""" permet de transformer un objet en json  ou en texte, normalement un 
objet n'est pas un texte.
"""
class TransactionSerializers(serializers.ModelSerializer) : 
   class Meta : 
        model = Transaction 
        """ champs que nous allons mettre dans le json"""
        fields = ['id', 'text', 'amount', 'create_at']
        """ les informations envoyées par l'utilisateur lors d' un POST, le reste c'est Django qui gère"""
        read_only_fields = ['id', 'create_at']

