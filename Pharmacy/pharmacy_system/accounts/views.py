from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import CustomUser, AdminProfile, CustomerProfile
from inventory.models import Medicine, CartItem

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.role == 'admin':
                AdminProfile.objects.create(user=user)
            elif user.role == 'customer':
                CustomerProfile.objects.create(user=user)
            auth_login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('customer_dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('customer_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def admin_dashboard(request):
    if request.user.role != 'admin':
        return redirect('login')
    return render(request, 'accounts/admin-dashboard.html')
@login_required
def customer_dashboard(request):
    if request.user.role != 'customer':
        return redirect('login')
    return render(request, 'accounts/customer_dashboard.html')

@login_required
def medicines_list(request):
    if request.user.role != 'customer':
        return redirect('login')
    medicines = Medicine.objects.all()
    return render(request, 'inventory/medicines_list.html', {'medicines': medicines})

@login_required
def add_to_cart(request, medicine_id):
    if request.user.role != 'customer':
        return redirect('login')
    medicine = Medicine.objects.get(id=medicine_id)
    customer_profile = request.user.customerprofile
    CartItem.objects.create(customer=customer_profile, medicine=medicine, quantity=1)
    return redirect('medicines_list')

@login_required
def cart(request):
    if request.user.role != 'customer':
        return redirect('login')
    customer_profile = request.user.customerprofile
    cart_items = CartItem.objects.filter(customer=customer_profile)
    return render(request, 'inventory/cart.html', {'cart_items': cart_items})

@login_required
def pay(request):
    if request.user.role != 'customer':
        return redirect('login')
    customer_profile = request.user.customerprofile
    CartItem.objects.filter(customer=customer_profile).delete()
    return render(request, 'inventory/payment_confirmation.html')