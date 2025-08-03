from django.contrib import admin
from .models import Listing, Booking

# Register your models here.

@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'available', 'id')
    list_filter = ('available', 'price')
    search_fields = ('title', 'description')
    ordering = ('-id',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('listing', 'user', 'start_date', 'end_date', 'id')
    list_filter = ('start_date', 'end_date')
    search_fields = ('user', 'listing__title')
    ordering = ('-id',)
