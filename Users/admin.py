from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    list_display = ("username","email"  , "is_staff" )
    # ویرایش
    fieldsets = (
        (None, {"fields": ("username", "email", "password" , "is_staff")}),
    )

    #اضافه کردن
    add_fieldsets = (
        (None, {
            "fields": ("username","email", "password1", "password2"), 
        }),
    )



admin.site.register(CustomUser , CustomUserAdmin)
# Register your models here.
