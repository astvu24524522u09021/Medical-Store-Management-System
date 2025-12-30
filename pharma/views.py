from django.shortcuts import render, redirect, get_object_or_404
from .models import Dealer, Medicine, Employee, Customer, Purchase
from .forms import DealerForm, MedicineForm, EmployeeForm, CustomerForm, PurchaseForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Product
from .forms import ProductForm

# DASHBOARD / HOME (LOGIN REQUIRED)

@login_required
def home(request):
    return render(request, 'pharma/index.html')


# LOGIN PAGE (PUBLIC)

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'pharma/login.html', {'error': 'Invalid username or password'})

    return render(request, 'pharma/login.html')


# REGISTER PAGE (PUBLIC)

def register_page(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password != confirm:
            return render(request, 'pharma/register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'pharma/register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'pharma/register.html')


# LOGOUT

def logout_user(request):
    logout(request)
    return redirect('login')



# DEALER CRUD

@login_required
def dealer_list(request):
    dealers = Dealer.objects.all()
    return render(request, 'pharma/dealer_list.html', {'dealers': dealers})

@login_required
def dealer_create(request):
    form = DealerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('dealer_list')
    return render(request, 'pharma/dealer_form.html', {'form': form})

@login_required
def dealer_update(request, id):
    dealer = get_object_or_404(Dealer, id=id)
    form = DealerForm(request.POST or None, instance=dealer)
    if form.is_valid():
        form.save()
        return redirect('dealer_list')
    return render(request, 'pharma/dealer_form.html', {'form': form})

@login_required
def dealer_delete(request, id):
    dealer = get_object_or_404(Dealer, id=id)
    dealer.delete()
    return redirect('dealer_list')



# MEDICINE CRUD

@login_required
def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'pharma/medicine_list.html', {'medicines': medicines})

@login_required
def medicine_create(request):
    form = MedicineForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('medicine_list')
    return render(request, 'pharma/medicine_form.html', {'form': form})

@login_required
def medicine_update(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    form = MedicineForm(request.POST or None, instance=medicine)
    if form.is_valid():
        form.save()
        return redirect('medicine_list')
    return render(request, 'pharma/medicine_form.html', {'form': form})

@login_required
def medicine_delete(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    medicine.delete()
    return redirect('medicine_list')



# EMPLOYEE CRUD

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'pharma/employee_list.html', {'employees': employees})

@login_required
def employee_create(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'pharma/employee_form.html', {'form': form})

@login_required
def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'pharma/employee_form.html', {'form': form})

@login_required
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect('employee_list')



# CUSTOMER CRUD

@login_required
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'pharma/customer_list.html', {'customers': customers})

@login_required
def customer_create(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'pharma/customer_form.html', {'form': form})

@login_required
def customer_update(request, id):
    customer = get_object_or_404(Customer, id=id)
    form = CustomerForm(request.POST or None, instance=customer)
    if form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'pharma/customer_form.html', {'form': form})

@login_required
def customer_delete(request, id):
    customer = get_object_or_404(Customer, id=id)
    customer.delete()
    return redirect('customer_list')



# PURCHASE CRUD

@login_required
def purchase_create(request):
    form = PurchaseForm(request.POST or None)
    if form.is_valid():
        purchase = form.save(commit=False)   # ❗ important

        product = purchase.product           # selected product
        product.quantity += purchase.qty     # stock increase
        product.save()                       # save product

        purchase.save()                      # save purchase
        return redirect('purchase_list')

    return render(request, 'pharma/purchase_form.html', {'form': form})

@login_required
def purchase_update(request, id):
    purchase = get_object_or_404(Purchase, id=id)
    old_qty = purchase.qty

    form = PurchaseForm(request.POST or None, instance=purchase)
    if form.is_valid():
        purchase = form.save(commit=False)

        diff = purchase.qty - old_qty
        product = purchase.product
        product.quantity += diff
        product.save()

        purchase.save()
        return redirect('purchase_list')

    return render(request, 'pharma/purchase_form.html', {'form': form})
@login_required
def purchase_delete(request, id):
    purchase = get_object_or_404(Purchase, id=id)

    product = purchase.product
    product.quantity -= purchase.qty
    product.save()

    purchase.delete()
    return redirect('purchase_list')
@login_required
def purchase_list(request):
    purchases = Purchase.objects.all()
    return render(request, 'pharma/purchase_list.html', {'purchases': purchases})


# ==========================
# PRODUCT CRUD
# ==========================

@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'pharma/product_list.html', {'products': products})


@login_required
def product_create(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'pharma/product_form.html', {'form': form})


@login_required
def product_update(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'pharma/product_form.html', {'form': form})


@login_required
def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('product_list')
