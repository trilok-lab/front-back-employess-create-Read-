from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer

# --- API VIEWS ---
@api_view(['POST'])
def create_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Employee created successfully"})
    return Response(serializer.errors, status=400)

@api_view(['GET'])
def list_employees(request):
    employees = Employee.objects.all()
    serializer = EmployeeSerializer(employees, many=True)
    return Response(serializer.data)

# --- FRONTEND VIEWS ---
def index(request):
    return render(request, "index.html")

def add_employee(request):
    return render(request, "add_employee.html")

def view_employees(request):
    return render(request, "view_employees.html")
