from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Weblog)
class WeblogAdmin(admin.ModelAdmin):
    list_display=["title","author","published_date","category"]
    list_filter=["published_date","category","author"]
    search_fields=["title","author","category"]
    readonly_fields=["published_date"]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["title"]
    list_filter=["title"]
    search_fields=["title"]
    
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display=["title"]
    list_filter=["title"]
    search_fields=["title"]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display=["name","email","date"]
    list_filter=["date"]
    search_fields=["name","date","weblog"]