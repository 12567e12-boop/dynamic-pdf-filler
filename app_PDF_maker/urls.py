from django.urls import path
from .views import views_pdf_filler

urlpatterns = [
    path('', views_pdf_filler.index, name='home'),
    path('upload/', views_pdf_filler.upload_pdf, name='upload_pdf'),
    path('editor/<str:form_id>/', views_pdf_filler.editor, name='editor'),
    path('generate/', views_pdf_filler.generate_filled_pdf, name='generate_filled_pdf'),
]
