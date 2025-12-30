from django import forms
from .models import Dealer, Medicine, Employee, Customer, Purchase, Product


class DealerForm(forms.ModelForm):
    class Meta:
        model = Dealer
        fields = '__all__'


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = '__all__'


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'dealer': forms.Select(attrs={'class': 'form-control'})
        }


class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = '__all__'
