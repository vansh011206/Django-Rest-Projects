from django.urls import path, include
from . import views

urlpatterns = [
    path('students/',views.StudentsView),
    path('students/<str:StudentID>/',views.StudentDetailView),
    path('employees/',views.EmployeesView.as_view()),
    path('employees/<str:emp_id>/',views.EmployeeDetailView.as_view())
]