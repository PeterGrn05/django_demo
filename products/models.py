from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Cabinet(models.Model):
    """Кабинет стоматологии"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Номер Кабинета")

    class Meta:
        verbose_name = "Кабинет"
        verbose_name_plural = "Кабинет"
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(models.Model):
    """Врач-стоматолог"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Имя Фамилия Врача")

    class Meta:
        verbose_name = "Врач"
        verbose_name_plural = "Врачи"
        ordering = ['name']

    def __str__(self):
        return self.name





class Service(models.Model):
    """Услуга"""
    name = models.CharField(max_length=200, verbose_name="Название Услуги")
    cabinet = models.ForeignKey(Cabinet, on_delete=models.CASCADE, verbose_name="Кабинет")
    description = models.TextField(blank=True, verbose_name="Описание")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Врач")
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name="Цена"
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name="Изображение услуги"
    )

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def final_price(self):
        """Расчетная цена"""
        return self.price
