# core/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from .models import Donor, BloodRequest, COMPATIBLE
from .forms import DonorForm, BloodRequestForm
# --- Added these imports for JSON logic ---
import json
import os
from django.conf import settings


def home(request):
    latest_donors = Donor.objects.order_by('-created_at')[:5]
    open_requests = BloodRequest.objects.filter(status='Open').order_by('-created_at')[:5]
    return render(request, 'core/home.html', {
        'latest_donors': latest_donors,
        'open_requests': open_requests,
})

# --- MODIFIED THIS FUNCTION ---
def donor_list(request):
    # Get the search queries from the URL
    q_city = request.GET.get('city', '')
    q_bg = request.GET.get('bg', '')

    # Start with all donors from the DB
    donors = Donor.objects.all()

    # Filter by city if provided
    if q_city:
        donors = donors.filter(city__icontains=q_city)  # case-insensitive match

    # Filter by blood group if provided
    if q_bg:
        donors = donors.filter(blood_group=q_bg)

    blood_groups_list = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

    context = {
        'donors': donors,
        'q_city': q_city,
        'q_bg': q_bg,
        'blood_groups': blood_groups_list,
    }
    return render(request, 'core/donor_list.html', context)


def donor_create(request):
    if request.method == 'POST':
        form = DonorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('donor_list')
    else:
        form = DonorForm()
    return render(request, 'core/donor_form.html', {'form': form})


def request_list(request):
    reqs = BloodRequest.objects.order_by('-created_at')
    return render(request, 'core/request_list.html', {'requests': reqs})


def request_create(request):
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('request_list')
    else:
        form = BloodRequestForm()
    return render(request, 'core/request_form.html', {'form': form})


def match_donors(request, req_id):
    br = get_object_or_404(BloodRequest, id=req_id)
    compatible = COMPATIBLE.get(br.blood_group, set())
    matches = Donor.objects.filter(available=True, blood_group__in=compatible, city__iexact=br.city)
    return render(request, 'core/match.html', {'req': br, 'matches': matches})


# --- Tiny JSON API (no DRF) ---
def api_donors(request):
    donors = list(Donor.objects.values('id','name','blood_group','city','phone','available'))
    return JsonResponse({'count': len(donors), 'results': donors})


def api_requests(request):
    reqs = list(BloodRequest.objects.values('id','patient_name','blood_group','city','needed_by','status','contact_phone'))
    return JsonResponse({'count': len(reqs), 'results': reqs})