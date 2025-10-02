from django.contrib import admin
from .models import Contact
# Register your models here.

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display=("name","time","email")
    list_filter=("time",)
    search_fields=("name",)
    readonly_fields=("name","email","number","message","time")