from django.db import models
from rooms.models import Room


class Booking(models.Model):
    room = models.OneToOneField(Room, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    date = models.DateField()
    start_hour = models.PositiveIntegerField()
    end_hour = models.PositiveIntegerField()
    note = models.TextField(blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Booking {self.id} - {self.customer_name}'
