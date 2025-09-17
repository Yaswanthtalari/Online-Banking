# transactions/models.py

from django.db import models
from accounts.models import UserProfile

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('Deposit', 'Deposit'),
        ('Withdrawal', 'Withdrawal'),
        ('Transfer', 'Transfer'),
    )
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    recipient_account_number = models.CharField(max_length=20, blank=True, null=True)  # For transfers
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.TextField()

    def __str__(self):
        return f'{self.transaction_type} - {self.amount} - {self.timestamp}'
    
    
