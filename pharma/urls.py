from django.urls import path
from . import views

urlpatterns = [

    # AUTH
    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('logout/', views.logout_user, name='logout'),

    # HOME
    path('', views.home, name='home'),

    # DEALERS
    path('dealers/', views.dealer_list, name='dealer_list'),
    path('dealer/add/', views.dealer_create, name='dealer_create'),
    path('dealer/edit/<int:id>/', views.dealer_update, name='dealer_update'),
    path('dealer/delete/<int:id>/', views.dealer_delete, name='dealer_delete'),

    # MEDICINES
    path('medicines/', views.medicine_list, name='medicine_list'),
    path('medicine/add/', views.medicine_create, name='medicine_create'),
    path('medicine/edit/<int:id>/', views.medicine_update, name='medicine_update'),
    path('medicine/delete/<int:id>/', views.medicine_delete, name='medicine_delete'),

    # EMPLOYEES
    path('employees/', views.employee_list, name='employee_list'),
    path('employee/add/', views.employee_create, name='employee_create'),
    path('employee/edit/<int:id>/', views.employee_update, name='employee_update'),
    path('employee/delete/<int:id>/', views.employee_delete, name='employee_delete'),

    # CUSTOMERS
    path('customers/', views.customer_list, name='customer_list'),
    path('customer/add/', views.customer_create, name='customer_create'),
    path('customer/edit/<int:id>/', views.customer_update, name='customer_update'),
    path('customer/delete/<int:id>/', views.customer_delete, name='customer_delete'),

    # PRODUCTS
    path('products/', views.product_list, name='product_list'),
    path('product/add/', views.product_create, name='product_create'),
    path('product/edit/<int:id>/', views.product_update, name='product_update'),
    path('product/delete/<int:id>/', views.product_delete, name='product_delete'),

    # PURCHASE
    path('purchases/', views.purchase_list, name='purchase_list'),
    path('purchase/add/', views.purchase_create, name='purchase_create'),
    path('purchase/edit/<int:id>/', views.purchase_update, name='purchase_update'),
    path('purchase/delete/<int:id>/', views.purchase_delete, name='purchase_delete'),
]
