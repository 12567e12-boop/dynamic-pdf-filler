from django.db import models
import uuid

# ==============================
# Generic PDF Form Data
# ==============================

class GenericPDFForm(models.Model):
    """
    Generic model to store data for any filled PDF.
    Replaces the old 'Requisicion' model with a more flexible structure.
    """
    id = models.CharField(max_length=50, primary_key=True, editable=False)
    
    # Metadata
    title = models.CharField(max_length=200, default="Untitled Form")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Storage for dynamic fields (The key to flexibility)
    # Stores: {'field_name': 'value', 'notes': '...', 'items': [...]}
    form_data = models.JSONField(default=dict, blank=True)
    
    # Link to the generated PDF
    pdf_file = models.FileField(upload_to="filled_forms/", blank=True, null=True)
    
    # Optional: status tracking
    status = models.CharField(max_length=20, default="draft", choices=[
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('archived', 'Archived')
    ])

    def save(self, *args, **kwargs):
        if not self.id:
            # Generate a clean, unique ID (e.g., FORM-20240101-ABCD)
            # using a short UUID part
            uid = str(uuid.uuid4())[:8].upper()
            self.id = f"FORM-{uid}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.id} - {self.title}"

# ==============================
# REMOVED MODELS:
# - Empleado (Deleted for privacy/cleanup)
# - Nomina (Deleted for privacy/cleanup)
# - Material/DetalleRequisicion (Merged into GenericPDFForm.form_data)
# ==============================
