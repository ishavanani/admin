from django.db import models

# Create your models here.
class Contact(models.Model):
    contact_n = models.CharField(max_length=100)
    contact_e = models.CharField(max_length=100)
    contact_s = models.CharField(max_length=100)
    contact_m = models.CharField(max_length=200)