from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import swiggy,swiggyadmin
admin.site.register(swiggy,swiggyadmin)
