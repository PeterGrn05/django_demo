from django import forms
from django.contrib.auth.models import User
from .models import Appointment, AppointmentStatus, Clinic


class AppointmentForm(forms.ModelForm):
    """Форма для создания/редактирования заказа"""

    class Meta:
        model = Appointment
        fields = ['status', 'clinic', 'appointment_date', 'customer']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'clinic': forms.Select(attrs={'class': 'form-control'}),
            'appointment_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'customer': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем подсказки к полям

        self.fields['appointment_date'].help_text = 'Дата и время записи'