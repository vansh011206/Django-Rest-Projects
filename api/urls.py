from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeesViewSet, basename='employees')

urlpatterns = [
    path('students/',views.StudentsView),
    path('students/<str:StudentID>/',views.StudentDetailView),
    
    path('', include(router.urls)),
    # path('employees/',views.EmployeesView.as_view()),
    # path('employees/<str:emp_id>/',views.EmployeeDetailView.as_view())
    path('blogs/',views.BlogView.as_view()),
    path('comments/',views.CommentView.as_view()),
    path('blogs/<int:pk>/',views.BlogDetailView.as_view()),
    path('comments/<int:pk>/',views.CommentDetailView.as_view()),
]