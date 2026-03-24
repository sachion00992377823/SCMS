from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User, StaffProfile
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('email', 'username', 'role', 'is_verified', 'is_staff')
    list_filter = ('role', 'is_verified')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role', 'is_verified')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('role', 'is_verified')}),
    )
    ordering = ('email',)
    search_fields = ('email', 'username')


admin.site.register(Department)
admin.site.register(StaffProfile)
