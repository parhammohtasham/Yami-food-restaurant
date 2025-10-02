from django.shortcuts import render
from .models import Foods , Gallery
# Create your views here.

def home(request):
    foods=Foods.objects.all()
    galleries=Gallery.objects.all()
    context={
        "foods":foods,
        "galleries":galleries
    }
    return render(request,'foods/home.html',context)

def food_detail(request , id):
    food=Foods.objects.get(pk=id)
    context={
        'food':food
    }
    return render(request,'foods/detail.html',context)

def menu(request):
    foods=Foods.objects.all()
    context={
        "foods":foods
    }
    return render(request,'menu.html',context)


def about(request):
    return render(request,'about.html')

def gallery(request):
    galleries=Gallery.objects.all()
    context={
        'galleries':galleries
    }
    return render(request,'gallery.html',context)