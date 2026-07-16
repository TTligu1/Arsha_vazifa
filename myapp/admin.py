from django.contrib import admin
from .models import Portfolio, Type


class AdminPortfolio(admin.ModelAdmin):
    list_display = ['id', 'nomi', 'company_name', 'date', 'rasm1']


admin.site.register(Portfolio, AdminPortfolio)


class AdminType(admin.ModelAdmin):
    list_display = ['id', 'nomi']


admin.site.register(Type, AdminType)