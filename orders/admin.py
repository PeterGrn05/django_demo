from django.contrib import admin

from orders.models import Appointment, AppointmentItem, AppointmentStatus, Clinic

# Register your models here.

@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    ...

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    ...

@admin.register(AppointmentStatus)
class AppointmentStatusAdmin(admin.ModelAdmin):
    ...

@admin.register(AppointmentItem)
class AppointmentItemAdmin(admin.ModelAdmin):
    ...