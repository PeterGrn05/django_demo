from django.contrib import admin
from products.models import Cabinet, Service, Doctor


# Register your models here.
@admin.register(Service)
class ProductAdmin(admin.ModelAdmin):
    ...

@admin.register(Cabinet)
class CategoryAdmin(admin.ModelAdmin):
    ...

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    ...
