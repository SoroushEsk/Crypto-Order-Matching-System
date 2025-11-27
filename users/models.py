from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(models.Model):
    class Meta:
        db_table = 'users'

    username = models.CharField(
        max_length=100,
        unique=True,
    )
    password = models.CharField(
        max_length=100
    )
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"username: {self.username}, balance: {self.balance}"

    def increase_balance(self, amount):
        """Increase user balance by specified amount"""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.save()

    def decrease_balance(self, amount):
        """Decrease user balance by specified amount"""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if self.balance < amount:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.save()
