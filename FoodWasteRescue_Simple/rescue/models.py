from django.db import models
from django.contrib.auth.models import User

class Donation(models.Model):
    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="donations")
    food_name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=60)
    description = models.TextField(blank=True)
    pickup_address = models.CharField(max_length=250)
    is_claimed = models.BooleanField(default=False)
    claimed_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="claimed_donations"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.food_name
