from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PharmacistForm, EmployeeForm, MedicineForm
from .models import Pharmacist, Employee, Medicine

@login_required
def manage_pharmacist(request):
    if request.user.role != 'admin':
        return redirect('login')
    pharmacists = Pharmacist.objects.all()
    return render(request, 'inventory/manage_pharmacist.html', {'pharmacists': pharmacists})

@login_required
def add_pharmacist(request):
    if request.user.role != 'admin':
        return redirect('login')
    if request.method == 'POST':
        form = PharmacistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_pharmacist')
    else:
        form = PharmacistForm()
    return render(request, 'inventory/add_pharmacist.html', {'form': form})

@login_required
def edit_pharmacist(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    pharmacist = get_object_or_404(Pharmacist, pk=pk)
    if request.method == 'POST':
        form = PharmacistForm(request.POST, instance=pharmacist)
        if form.is_valid():
            form.save()
            return redirect('manage_pharmacist')
    else:
        form = PharmacistForm(instance=pharmacist)
    return render(request, 'inventory/edit_pharmacist.html', {'form': form})

@login_required
def delete_pharmacist(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    pharmacist = get_object_or_404(Pharmacist, pk=pk)
    pharmacist.delete()
    return redirect('manage_pharmacist')

@login_required
def manage_employee(request):
    if request.user.role != 'admin':
        return redirect('login')
    employees = Employee.objects.all()
    return render(request, 'inventory/manage_employee.html', {'employees': employees})

@login_required
def add_employee(request):
    if request.user.role != 'admin':
        return redirect('login')
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_employee')
    else:
        form = EmployeeForm()
    return render(request, 'inventory/add_employee.html', {'form': form})

@login_required
def edit_employee(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('manage_employee')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'inventory/edit_employee.html', {'form': form})

@login_required
def delete_employee(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return redirect('manage_employee')

@login_required
def manage_medicine(request):
    if request.user.role != 'admin':
        return redirect('login')
    medicines = Medicine.objects.all()
    return render(request, 'inventory/manage_medicine.html', {'medicines': medicines})

@login_required
def add_medicine(request):
    if request.user.role != 'admin':
        return redirect('login')
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_medicine')
    else:
        form = MedicineForm()
    return render(request, 'inventory/add_medicine.html', {'form': form})

@login_required
def edit_medicine(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('manage_medicine')
    else:
        form = MedicineForm(instance=medicine)
    return render(request, 'inventory/edit_medicine.html', {'form': form})

@login_required
def delete_medicine(request, pk):
    if request.user.role != 'admin':
        return redirect('login')
    medicine = get_object_or_404(Medicine, pk=pk)
    medicine.delete()
    return redirect('manage_medicine')