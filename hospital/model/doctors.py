from django.db import models
from .users import User
from .specialties import Specialty

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    specialty = models.ForeignKey(Specialty, on_delete=models.SET_NULL, null=True, blank=True)
    license_number = models.CharField(max_length=50, unique=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    bio = models.TextField(blank=True, null=True) # Vector para Stored XSS

    def __str__(self):
        return f"Dr. {self.user.last_name} - {self.specialty}"