from django.contrib import admin
from .models import Course,Enrollment
from app_user.models import User_info
from django.contrib.auth.models import User
# Register your models here.


class MembershipInline(admin.StackedInline):
    model = Enrollment
    extra = 0
class manage_course(admin.ModelAdmin):
    list_display = ['Title', 'Date_open', 'Date_close', 'Is_open', 'Is_full']
    list_filter = ['Is_open','Is_full']
    search_fields = ['Title']
    fields = ('Title','image' , 'Info','Date_open', 'Date_close', ('Is_open', 'Is_full'))
    inlines = [
        MembershipInline,
               ]
    exclude = ["enroll_user_info"]


admin.site.register(Course, manage_course)