from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FinancialRecord

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']
    fieldsets = UserAdmin.fieldsets + (('Role Management', {'fields': ('role',)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (('Role Management', {'fields': ('role',)}),)

class FinancialRecordAdmin(admin.ModelAdmin):
    list_display = ['transaction_type', 'amount', 'category', 'date', 'created_by', 'is_deleted']
    list_filter = ['transaction_type', 'is_deleted', 'created_by__role']
    search_fields = ['category', 'description']

admin.site.register(User, CustomUserAdmin)
admin.site.register(FinancialRecord, FinancialRecordAdmin)