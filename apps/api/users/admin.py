from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import User


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = [
        "id",
        "email",
        "full_name",
        "is_active",
        "date_joined",
        "last_login",
    ]
    fieldsets = (
        ("Профиль", {"fields": (
        "password", "email", "first_name", "last_name", "middle_name",)}),
        ("Права и разрешения", {"fields": ("is_staff", "is_active", "is_superuser",)}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "middle_name",
                    "password1",
                    "password2",
                    "is_staff",
                    "is_active",
                    "is_superuser",
                ),
            },
        ),
    )
    search_fields = ["email", "first_name", "last_name", "middle_name", "id"]
    ordering = ["id"]



admin.site.register(User, CustomUserAdmin)
