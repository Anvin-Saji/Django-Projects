from django.contrib import admin

# Register your models here.
from .models import Product
class productAdmin(admin.ModelAdmin):
    pass
admin.site.register(Product,productAdmin)