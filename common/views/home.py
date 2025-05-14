# In your DJANGO_crm_trial\django-crm\common\views\home.py
from django.shortcuts import render

def home(request):
    return render(request, 'common/home.html')