from rest_framework import permissions

from .models import Course
from enrollments.models import Enrollment

class IsEnrolled(permissions.BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        course_id = view.kwargs.get('course_pk')
        if not course_id:
            return False

        return Enrollment.objects.filter(user=request.user, course_id=course_id).exists()   