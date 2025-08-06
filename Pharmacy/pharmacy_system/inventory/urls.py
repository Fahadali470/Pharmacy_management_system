from django.urls import path
from . import views

urlpatterns = [
    path('manage_pharmacist/', views.manage_pharmacist, name='manage_pharmacist'),
    path('add_pharmacist/', views.add_pharmacist, name='add_pharmacist'),
    path('edit_pharmacist/<int:pk>/', views.edit_pharmacist, name='edit_pharmacist'),
    path('delete_pharmacist/<int:pk>/', views.delete_pharmacist, name='delete_pharmacist'),
    path('manage_employee/', views.manage_employee, name='manage_employee'),
    path('add_employee/', views.add_employee, name='add_employee'),
    path('edit_employee/<int:pk>/', views.edit_employee, name='edit_employee'),
    path('delete_employee/<int:pk>/', views.delete_employee, name='delete_employee'),
    path('manage_medicine/', views.manage_medicine, name='manage_medicine'),
    path('add_medicine/', views.add_medicine, name='add_medicine'),
    path('edit_medicine/<int:pk>/', views.edit_medicine, name='edit_medicine'),
    path('delete_medicine/<int:pk>/', views.delete_medicine, name='delete_medicine'),
]