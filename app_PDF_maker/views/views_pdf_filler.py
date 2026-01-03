from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from core.models import GenericPDFForm

def index(request):
    return render(request, 'app_PDF_maker/home.html')

def upload_pdf(request):
    if request.method == 'POST' and request.FILES.get('pdf_file'):
        pdf_file = request.FILES['pdf_file']
        
        # Create new form instance
        form_entry = GenericPDFForm.objects.create(
            title=pdf_file.name,
            pdf_file=pdf_file
        )
        
        return redirect('editor', form_id=form_entry.id)
    
    return render(request, 'app_PDF_maker/pdf_upload.html')

def editor(request, form_id):
    form_entry = get_object_or_404(GenericPDFForm, id=form_id)
    return render(request, 'app_PDF_maker/pdf_editor.html', {
        'form_entry': form_entry
    })

import json
import io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def generate_filled_pdf(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            form_id = data.get('form_id')
            fields = data.get('fields', [])
            
            form_entry = get_object_or_404(GenericPDFForm, id=form_id)
            original_pdf_path = form_entry.pdf_file.path
            
            # Read Original PDF
            reader = PdfReader(original_pdf_path)
            writer = PdfWriter()
            
            # Map fields by page {1: [field1, field2], 2: [...]}
            fields_by_page = {}
            for field in fields:
                p = field['page']
                if p not in fields_by_page:
                    fields_by_page[p] = []
                fields_by_page[p].append(field)

            # Iterate pages
            for i, page in enumerate(reader.pages):
                page_num = i + 1
                
                # Create Overlay
                packet = io.BytesIO()
                # Use page size from original PDF
                width = float(page.mediabox.width)
                height = float(page.mediabox.height)
                
                c = canvas.Canvas(packet, pagesize=(width, height))
                
                if page_num in fields_by_page:
                    for field in fields_by_page[page_num]:
                        text = field.get('value', '')
                        x = float(field['x'])
                        y = float(field['y'])
                        w = float(field['width'])
                        h = float(field['height'])
                        
                        # Draw text (simple)
                        c.setFont("Helvetica", 12)
                        # Center vertically in the box roughly? Or just draw at bottom-left + padding
                        c.drawString(x + 2, y + h/4, text) 
                        
                        # Debug box (optional) - user might want invisible forms
                        # c.rect(x, y, w, h)
                
                c.save()
                packet.seek(0)
                
                # Merge
                overlay_pdf = PdfReader(packet)
                page.merge_page(overlay_pdf.pages[0])
                writer.add_page(page)
            
            # Return new PDF
            output_stream = io.BytesIO()
            writer.write(output_stream)
            output_stream.seek(0)
            
            response = HttpResponse(output_stream, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="filled_{form_id}.pdf"'
            return response

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)
