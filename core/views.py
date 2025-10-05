from django.shortcuts import render, get_object_or_404
from .models import Announcements

# Create your views here.

def home(request):
  return render(request, "home.html", {'title' : 'Home'})


def home(request):
  return render(request, 'home.html')

def announcements_list(request):
  announcements = Announcements.objects.all().order_by('-created')
  return render(request, 'announcements_list.html', {'announcements': announcements})

def announcement_detail(request, pk):
  announcement = get_object_or_404(Announcements, pk=pk)
  return render(request, 'announcement_detail.html', {'announcement': announcement})