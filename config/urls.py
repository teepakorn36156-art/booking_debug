from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rooms.urls')),
    path('booking/', include('bookings.urls')),
    path('payment/', include('payments.urls')),
]
