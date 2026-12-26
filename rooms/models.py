from django.db import models


class Room(models.Model):
    name = models.CharField(max_length=100, unique=True)
    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2)
    capacity = models.PositiveIntegerField(default=10)

    def __str__(self):
        return self.name
