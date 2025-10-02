from django.urls import path
from . import views
app_name="food"

urlpatterns = [
    path('',views.home, name="home"),
    path('menu/<int:id>/',views.food_detail,name="detail"),
    path('menu/', views.menu, name="menu"),
    path('about/', views.about, name="about"),
    path('gallery/',views.gallery,name="gallery")
]
