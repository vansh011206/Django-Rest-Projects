from django.urls import path, include
from . import views

urlpatterns = [
    path('students/',views.StudentsView),
    path('students/<str:StudentID>/',views.StudentDetailView),
    
]