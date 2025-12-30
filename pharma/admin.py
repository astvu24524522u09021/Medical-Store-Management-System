from django.contrib import admin
from .models import Dealer, Medicine, Employee, Customer, Purchase

admin.site.register(Dealer)
admin.site.register(Medicine)
admin.site.register(Employee)
admin.site.register(Customer)
admin.site.register(Purchase)
