from django.contrib import admin
from .models import Donation

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("food_name", "donor", "quantity", "pickup_address", "is_claimed", "created_at")
    list_filter = ("is_claimed", "created_at")
    search_fields = ("food_name", "pickup_address", "donor__username")
