# Ex02 Django ORM Web Application
## Date: 01.12.26

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 foods

## PROGRAM
~~~admin.py
from django.contrib import admin
from .models import swiggy,swiggyAdmin
admin.site.register(swiggy,swiggyAdmin)
models.py
from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    rate=models.IntegerField()
    fname=models.CharField(max_length=100)
    fno=models.IntegerField()
    rating=models.FloatField()

class swiggyAdmin(swiggy.swiggyAdmin):
    list_display=('fname','rate','fno','rating')~~~


## OUTPUT

![alt text](<Screenshot 2026-12-01 135303.png>)

## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
