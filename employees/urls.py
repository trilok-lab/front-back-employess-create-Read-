from django.urls import path
from . import views

urlpatterns = [
    # API
    path('api/employees/', views.create_employee, name='create_employee'),
    path('api/employees/list/', views.list_employees, name='list_employees'),

    # Frontend
    path('', views.index, name='index'),
    path('add/', views.add_employee, name='add_employee'),
    path('view/', views.view_employees, name='view_employees'),
]
