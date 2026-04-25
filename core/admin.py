from django.contrib import admin
from .models import Profile, Contract, TimeLog

# Te klasy (tzw. ModelAdmin) sprawią, że panel będzie czytelniejszy 
# (np. dodadzą wyszukiwarkę i filtrowanie z boku)

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('user', 'contract_type', 'start_date', 'end_date', 'hourly_rate')
    list_filter = ('contract_type',)
    search_fields = ('user__username', 'user__last_name')

@admin.register(TimeLog)
class TimeLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'hours')
    list_filter = ('date', 'user')
    search_fields = ('description',)

admin.site.register(Profile)
