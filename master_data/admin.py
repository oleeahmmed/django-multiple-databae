from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Company, CustomUser

# Company মডেল রেজিস্টার করুন
admin.site.register(Company)

# CustomUser মডেলকে UserAdmin ব্যবহার করে রেজিস্টার করুন
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (('Company Info'), {'fields': ('company_code', 'company_name', 'employee_id', 'phone', 'designation', 'is_company_owner')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (('Company Info'), {'fields': ('company_code', 'company_name', 'employee_id', 'phone', 'designation', 'is_company_owner')}),
    )
    list_display = ('username', 'email', 'company_name', 'employee_id', 'is_staff')
    search_fields = ('username', 'email', 'company_name', 'employee_id')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups', 'company_name')
