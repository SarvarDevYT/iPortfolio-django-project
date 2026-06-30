from django.shortcuts import render
from .models import Profile

def index(request):
    profile = Profile.objects.first()
    return render(request, 'portfolio/index.html', {'profile': profile})
