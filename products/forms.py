from django import forms
from .models import Service


class ProductForm(forms.ModelForm):
    """Форма для создания/редактирования товара"""

    class Meta:
        model = Service
        fields = [
            'name', 'cabinet', 'description',
            'doctor', 'price', 'image'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'cabinet': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),

            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем подсказки к полям
        self.fields['price'].help_text = 'Цена в рублях'

        self.fields['image'].help_text = 'Изображение товара (опционально)'