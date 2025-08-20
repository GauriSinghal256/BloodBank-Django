from django.urls import path
from . import views


urlpatterns = [
path('', views.home, name='home'),
path('donors/', views.donor_list, name='donor_list'),
path('donate/', views.donor_create, name='donor_create'),
path('requests/', views.request_list, name='request_list'),
path('request/new/', views.request_create, name='request_create'),
path('match/<int:req_id>/', views.match_donors, name='match_donors'),
    path('donate/', views.donor_create, name='donor_create'), 

# tiny JSON API
path('api/donors/', views.api_donors),
path('api/requests/', views.api_requests),
]