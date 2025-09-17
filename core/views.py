from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def hello(request):
    return HttpResponse('Hello.')

def home(request):
    return render(request, 'home.html', {'title': 'Home'})

def about(request):
    context = {
        'name': 'Arnelli A. Delloro',
        'student_id': '2014-02900',
        'title': 'About'
    }
    return render(request, 'about.html', context)