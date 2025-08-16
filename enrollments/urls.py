from django.urls import path
from .views import EnrollmentList, EnrollmentByUser, EnrollmentByCourse

urlpatterns = [
    path('', EnrollmentList.as_view(), name='enrollment-list'),
    path('<int:pk>/', EnrollmentByCourse.as_view(), name='enrollment-detail'),
    path('users/<int:user_id>/courses/', EnrollmentByUser.as_view(), name='user-courses'),
]