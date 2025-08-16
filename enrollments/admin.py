from django.contrib import admin
from .models import Enrollment



@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_name', 'course_title')

    def user_name(self, obj):
        return obj.user.username
    user_name.short_description = 'User'

    def course_title(self, obj):
        return obj.course.title
    course_title.short_description = 'Course'
