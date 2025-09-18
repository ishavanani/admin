from django.db import models

# Create your models here.
class register(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    uploaded_fileR = models.FileField(default='')

class addAdminM(models.Model):
    exampleInputName1 = models.CharField(max_length=100)
    exampleInputEmail1 = models.CharField(max_length=100)
    exampleInputPassword1 = models.CharField(max_length=100)
    uploaded_file = models.FileField(upload_to='')

class addSliderM(models.Model):
    slider_title = models.CharField(max_length=200)
    slider_contain = models.CharField(max_length=500)
    slider_file = models.FileField(default='')

class addOfferM(models.Model):
    offer_title = models.CharField(max_length=200)
    offer_contain = models.CharField(max_length=500)
    offer_file = models.FileField(default='')

class addPhotoM(models.Model):
    photo_title = models.CharField(max_length=200)
    photo_contain = models.CharField(max_length=500)
    photo_file = models.FileField(default='')

class addCardM(models.Model):
    card_title = models.CharField(max_length=200)
    card_contain = models.CharField(max_length=500)
    card_file = models.FileField(default='')
    card_date = models.DateField(default='')