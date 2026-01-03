# Legacy views removed. 
# New logic will be in views_pdf_filler.py
from django.shortcuts import render

def index(request):
    return render(request, 'app_PDF_maker/index.html')
