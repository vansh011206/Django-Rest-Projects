from django.shortcuts import render
# from django.http import JsonResponse
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from students.models import Student
from .serializers import EmployeeSerializer, StudentSerializer
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from Employees.models import Employees
from rest_framework import mixins, generics , viewsets
from .paginations import CustomPagination
from Employees.filters import EmployeeFilter

# Create your views here.

@api_view(['GET','POST'])
def StudentsView(request):
    if request.method == 'GET':
        # get all the data from the students database
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 

@api_view(['GET','PUT','DELETE'])  
def StudentDetailView(request, StudentID):
    try:
        student = Student.objects.get(StudentID=StudentID)    
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    
    

# class EmployeesView(APIView):
#     def get(self, request):
#         employees = Employees.objects.all()
#         serializer = EmployeeSerializer(employees, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def post(self, request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    
# class EmployeeDetailView(APIView):
#     def get_object(self, emp_id):
#         # this will bring the object of the employee with the given emp_id
#         try:
#             return Employees.objects.get(emp_id=emp_id)
#         except Employees.DoesNotExist:
#             return None

#     def get(self, request, emp_id):
#         employee = self.get_object(emp_id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data, status=status.HTTP_200_OK)
 
#     def put(self, request, emp_id):
#         employee = self.get_object(emp_id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, emp_id):
#         employee = self.get_object(emp_id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)  
    

# class EmployeesView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeeSerializer
    
#     def get(self, request):
#         return self.list(request)
#     def post(self, request):
#         return self.create(request)
    
    
# class EmployeeDetailView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeeSerializer
#     lookup_field = 'emp_id'
    
#     def get(self, request, emp_id):
#         return self.retrieve(request, emp_id=emp_id)
    
#     def put(self, request, emp_id):
#         return self.update(request, emp_id=emp_id)
    
#     def delete(self, request, emp_id):
#         return self.destroy(request, emp_id=emp_id)  

# Generics

# class EmployeesView(generics.ListCreateAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeeSerializer
    
# class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeeSerializer
#     lookup_field = 'emp_id'
    
# Viewsets
    
# class EmployeesViewSet(viewsets.ViewSet):
#     def list(self, request):
#         queryset = Employees.objects.all()
#         serializer = EmployeeSerializer(queryset, many=True)
#         return Response(serializer.data)
    
#     def create(self, request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def retrieve(self, request, pk=None):
#         try:
#             employee = Employees.objects.get(emp_id=pk)
#         except Employees.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data)
#     def update(self, request, pk=None):
#         try:
#             employee = Employees.objects.get(emp_id=pk)
#         except Employees.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#     def destroy(self, request, pk=None):
#         try:
#             employee = Employees.objects.get(emp_id=pk)
#         except Employees.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# Model View Set

class EmployeesViewSet(viewsets.ModelViewSet):
    queryset = Employees.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = 'emp_id'
    pagination_class = CustomPagination
    filterset_class = EmployeeFilter
    

class BlogView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    
class CommentView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer  
    
class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'
    
class CommentDetailView(generics.RetrieveUpdateDestroyAPIView): 
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'    
          