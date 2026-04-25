from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum  # Importujemy funkcję sumującą
from .models import TimeLog, Contract
from .forms import TimeLogForm

@login_required 
def home(request):
    current_user = request.user
    contract = Contract.objects.filter(user=current_user).order_by('-start_date').first()

    if request.method == 'POST':
        form = TimeLogForm(request.POST)
        if form.is_valid() and contract:
            time_log = form.save(commit=False)
            time_log.user = current_user
            time_log.save()
            return redirect('home')
    else:
        form = TimeLogForm()

    # Pobieramy wpisy
    logs = TimeLog.objects.filter(user=current_user).order_by('-date')
    
    # Obliczamy sumę godzin dla zalogowanego użytkownika
    # 'hours__sum' to nazwa zmiennej, którą Django automatycznie wygeneruje
    total_hours_dict = logs.aggregate(Sum('hours'))
    total_hours = total_hours_dict['hours__sum'] or 0  # Jeśli brak wpisów, zwracamy 0

    return render(request, 'core/home.html', {
        'logs': logs, 
        'form': form, 
        'contract': contract,
        'total_hours': total_hours  # Przekazujemy sumę do szablonu
    })