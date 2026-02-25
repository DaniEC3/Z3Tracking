from django.contrib import admin
from .models import Account, Category, Subscription, Budget, Transaction

class TransactionInline(admin.TabularInline):
    model = Transaction
    extra = 0

class AccountAdmin(admin.ModelAdmin):
    inlines = [TransactionInline]
    list_display = ['user', 'type', 'balance']

# Register your models here.
admin.site.register(Account)
admin.site.register(Category)
admin.site.register(Subscription)
admin.site.register(Budget)
admin.site.register(Transaction)
