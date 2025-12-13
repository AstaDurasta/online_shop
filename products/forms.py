from django import forms
from .models import Category, Color, Size

class ProductFilterForm(forms.Form):
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False, label='Категория', empty_label="Все категории")
    color = forms.ModelChoiceField(queryset=Color.objects.all(), required=False, label='Цвет', empty_label="Любой цвет")
    size = forms.ModelChoiceField(queryset=Size.objects.all(), required=False, label='Размер', empty_label="Любой размер")