from django.contrib import admin
from .models import Indexform,Indeximage
# Register your models here.

class Indexadmin(admin.ModelAdmin):
    list_display = ['name','email','subject','message','contacted_at']
    readonly_fields = ['name','email','subject','message','contacted_at']

admin.site.register(Indexform , Indexadmin)
admin.site.register(Indeximage)