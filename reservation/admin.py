from django.contrib import admin
from .models import Reservation
# Register your models here.

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display=("date","time","name","phone","email")
    list_filter=("date","time")
    search_fields=("name","phone","email")
    readonly_fields=("name","phone","email","number","date","time")
