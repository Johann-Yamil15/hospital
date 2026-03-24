from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
        ('admin', 'Admin'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='patient')
    phone = models.CharField(max_length=20, blank=True, null=True)
    password_reset_token = models.CharField(max_length=100, blank=True, null=True)
    birth_date = models.DateField(null=True)

    # 👇 AGREGA ESTAS DOS VARIABLES 👇
    groups = models.ManyToManyField('auth.Group', related_name='hospital_user_set', blank=True)
    user_permissions = models.ManyToManyField('auth.Permission', related_name='hospital_user_permissions_set', blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"