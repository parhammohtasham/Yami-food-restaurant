from django.contrib import admin
from .models import Foods , Gallery
# Register your models here.

@admin.register(Foods)
class FoodAdmin(admin.ModelAdmin):
    list_display = ("name","price","rate","published_date")
    list_filter = ("published_date","type")
    search_fields = ("name",)
    list_editable = ("price","rate")


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display=("id",)