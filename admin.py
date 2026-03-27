from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'is_patient', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Flags', {'fields': ('is_patient',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Flags', {'fields': ('is_patient',)}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
