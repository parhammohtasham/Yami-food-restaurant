from django.shortcuts import render
from .forms import ReservstionForm
from .models import Reservation
# Create your views here.

def reserve(request):
    reserve_form = ReservstionForm()
    if request.method == 'POST':
        reserve_form=ReservstionForm(request.POST)
        if reserve_form.is_valid():
            reserve_form.save()
    else:
        reserve_form = ReservstionForm()
    context={}
    return render(request , 'reservation.html' , context)