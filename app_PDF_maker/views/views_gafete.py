# Legacy views removed.
from django.shortcuts import render

def home(request):
    return render(request, 'app_PDF_maker/home.html')
