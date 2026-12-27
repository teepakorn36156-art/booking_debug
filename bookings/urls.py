from django.urls import path
from . import views

urlpatterns = [
    path('', views.booking_form, name='booking_form'),
    path('list/', views.booking_list, name='booking_list'),#แก้ 2
]
