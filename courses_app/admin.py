from django.contrib import admin
from .models import Course, Lesson,  Material



@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'status')
    list_display_links = ('id', 'title')
    list_editable = ('price', 'status')


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'course_name', 'duration', 'status')
    list_display_links = ('id', 'title')
    ordering = ('course', 'title')

    def course_name(self, obj):
        return obj.course.title
    course_name.short_description = 'Course'

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'lesson')
    list_display_links = ('id', 'title')
    ordering = ('lesson__title',)
