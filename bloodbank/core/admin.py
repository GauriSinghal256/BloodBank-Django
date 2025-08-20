from django.contrib import admin
from .models import Donor, BloodRequest


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ("name","blood_group","city","available","last_donation_date")
    list_filter = ("blood_group","city","available")
    search_fields = ("name","phone","city")


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ("patient_name","blood_group","city","needed_by","status")
    list_filter = ("blood_group","city","status")
    search_fields = ("patient_name","hospital","city","contact_phone")