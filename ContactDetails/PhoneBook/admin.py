from django.contrib import admin
from .models import ContactBook

class ContactAdmin(admin.ModelAdmin):
    pass

admin.site.register(ContactBook, ContactAdmin)
