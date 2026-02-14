from django.db import models
from django.contrib.auth.models import User
from products.models import Service


class AppointmentStatus(models.Model):
    """Статус заказа"""
    name = models.CharField(max_length=50, unique=True, verbose_name="Название статуса")

    class Meta:
        verbose_name = "Статус заказа"
        verbose_name_plural = "Статусы заказов"
        ordering = ['name']

    def __str__(self):
        return self.name



class Clinic(models.Model):
    """Пункт выдачи"""
    address = models.CharField(max_length=300, unique=True, verbose_name="Адрес Клиники")

    class Meta:
        verbose_name = "Клиника"
        verbose_name_plural = "Клиники"
        ordering = ['address']

    def __str__(self):
        return self.address


class Appointment(models.Model):
    """Заказ"""
    status = models.ForeignKey(AppointmentStatus, on_delete=models.CASCADE, verbose_name="Статус записи")
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE, verbose_name="Адрес клиники")
    appointment_date = models.DateTimeField(verbose_name="Дата записи")
    customer = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Клиент")

    class Meta:
        verbose_name = "Запись"
        verbose_name_plural = "Запись"
        ordering = ['-appointment_date']

    def __str__(self):
        return f"Запись {self.customer.first_name}"


class AppointmentItem(models.Model):
    """Позиция в записи"""
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='items', verbose_name="Запись")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name="Услуга")
    quantity = models.IntegerField(verbose_name="Количество")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за единицу")

    class Meta:
        verbose_name = "Позиция записи"
        verbose_name_plural = "Позиции записей"
        unique_together = ['appointment', 'service']

    def __str__(self):
        return f"{self.service.name} x {self.quantity}"

    @property
    def total_price(self):
        """Общая стоимость позиции"""
        return self.quantity * self.price
