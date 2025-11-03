from django.contrib import admin
from app_user.models import User_info
from django.contrib.auth.models import User
# Register your models here.

class manage_User_info(admin.ModelAdmin):
    pass


admin.site.register(User_info, manage_User_info)