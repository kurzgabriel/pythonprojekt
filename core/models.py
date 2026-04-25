from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nr_albumu = models.CharField(max_length=20, blank=True)


class Contract(models.Model):
    CONTRACT_TYPES = [
        ('UOP', 'Umowa o pracę'),
        ('UZ', 'Umowa zlecenia'),
        ('WOL', 'Porozumienie wolontariackie'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    contract_type = models.CharField(max_length=3, choices=CONTRACT_TYPES)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)


class TimeLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    hours = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField()
