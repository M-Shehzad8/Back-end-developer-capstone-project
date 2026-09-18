from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    table_number = models.CharField(max_length=20)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - Table {self.table_number}"
