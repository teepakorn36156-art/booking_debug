from django.urls import path
from . import views

urlpatterns = [
    path('<int:pk>/pay/', views.BookingPayView.as_view(), name='booking_pay'),
]
