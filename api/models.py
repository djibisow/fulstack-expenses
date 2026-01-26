from django.db import models 
import uuid 

# Create your models here.
"""Création d'une classe transaction qui hérite de Model """
class Transaction( models.Model):
    """Caracteristique d'une transaction, id """
    id = models.UUIDField(primary_key=True, default= uuid.uuid4, editable= False)
    """ Texte de la transaction """
    text = models.CharField(max_length = 255)
    """ Montant de la transaction"""
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    """Date de création de la transaction"""
    create_at = models.DateTimeField(auto_now_add= True)

    class Meta :
        ordering = ['-create_at']
    
    def __str__(self):
        return f"{self.text} ({self.amount})"