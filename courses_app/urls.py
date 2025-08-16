from django.urls import path
from .views import CourseList, CourseDetail, CourseLessons, LessonDetail, MaterialDetail, MaterialList

urlpatterns = [

    path('', CourseList.as_view(), name='course-list'),
    path('<int:pk>/', CourseDetail.as_view(), name='course-detail'),

    path('<int:pk>/lessons/', CourseLessons.as_view(), name='course-lessons'),
    path('<int:course_pk>/lessons/<int:lesson_pk>/', LessonDetail.as_view(), name='lesson-detail'),

    path('<int:course_pk>/lessons/<int:lesson_pk>/materials/', 
         MaterialList.as_view(), name='material-list'),
    path('<int:course_pk>/lessons/<int:lesson_pk>/materials/<int:material_pk>/', 
         MaterialDetail.as_view(), name='material-detail'),
]
