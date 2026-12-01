from django.db import models

# Create your models here.
from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    fname=models.CharField(max_length=100)
    rate=models.IntegerField()
    fno=models.IntegerField()
    rating=models.FloatField()

class swiggyadmin(admin.ModelAdmin):
    list_display=('fname','rate','fno','rating')