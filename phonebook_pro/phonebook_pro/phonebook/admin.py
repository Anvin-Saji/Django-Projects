from django.contrib import admin
from .models import Contactbook

# Register your models here.
class ContactAdmin(admin.ModelAdmin):
    pass

admin.site.register(Contactbook, ContactAdmin)
