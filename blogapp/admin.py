from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Blog



class CustomUserAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name","bio","profile_picture","facebook","instagram","youtube","twitter") #default fields

admin.site.register(CustomUser, CustomUserAdmin)


class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "is_draft","category","created_at")
admin.site.register(Blog, BlogAdmin)   