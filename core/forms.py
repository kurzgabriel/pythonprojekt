from django import forms
from .models import TimeLog

class TimeLogForm(forms.ModelForm):
    class Meta:
        model = TimeLog
        fields = ['date', 'hours', 'description']
        # Dodajemy klasy Bootstrapa, żeby formularz ładnie wyglądał
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'hours': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'date': 'Data',
            'hours': 'Liczba godzin',
            'description': 'Opis wykonywanych zadań',
        }