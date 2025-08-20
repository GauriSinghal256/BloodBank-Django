from django import forms
from .models import Donor, BloodRequest


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ["name","age","gender","blood_group","phone","city","last_donation_date","available"]


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ["patient_name","blood_group","units_needed","hospital","city","needed_by","contact_phone","notes"]
        widgets = {
        'needed_by': forms.DateInput(attrs={'type': 'date'})
        }