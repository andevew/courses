from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Enrollment
from courses_app.models import Course
from .serializers import EnrollmentSerializer
from django.contrib.auth import get_user_model
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .permissions import IsOwnerOrAdmin



User = get_user_model()

@extend_schema(tags=['Enrollments'])
@extend_schema_view(
    get = extend_schema(
        summary = "List all enrollments (users signed up for courses)"
    ),
    post = extend_schema(
        summary = "Create a new enrollment(sign up user for a course)"
    ),
    delete = extend_schema(
        summary = "Delete an enrollment(Unsign user from a course)"
    )
)
class EnrollmentList(APIView):

    serializer_class = EnrollmentSerializer

    permission_classes = [IsAdminUser]

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated()]
        return [IsAdminUser()]                                                                          

    def get(self, request):
        enrollments = Enrollment.objects.all()
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    def post(self, request):
        user_id = request.data.get('user_id')
        course_id = request.data.get('course_id')

        if not user_id or not course_id:
            return Response(
                {'error': 'User ID and Course ID required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = get_object_or_404(User, pk=user_id)
        course = get_object_or_404(Course, pk=course_id)

        enrollment, created = Enrollment.objects.get_or_create(user=user, course=course)
        if created:
            return Response(
                {'success': 'Enrollment created successfully'},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {'message': 'User already enrolled in this course'},
            status=status.HTTP_200_OK
        )

    def delete(self, request):
        user_id = request.data.get('user_id')
        course_id = request.data.get('course_id')

        qs = Enrollment.objects.all()
        if user_id:
            qs = qs.filter(user_id=user_id)
        if course_id:
            qs = qs.filter(course_id=course_id)

        qs.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

@extend_schema(tags=['Enrollments'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get all user courses"
    ),
    delete = extend_schema(
        summary = "Delete all user courses"
    )
)
class EnrollmentByUser(APIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsOwnerOrAdmin]

    def get(self, request, user_id):
        user = get_object_or_404(User, id=user_id)
        enrollments = Enrollment.objects.filter(user_id=user)
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    def delete(self, request, user_id):
        user = get_object_or_404(User, id=user_id)
        Enrollment.objects.filter(user_id=user).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=['Enrollments'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get all users of a course"
    ),
    delete = extend_schema(
        summary = "Delete all enrollments for a course"
    )
)
class EnrollmentByCourse(APIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAdminUser]

    def get(self, request, pk):
        course = get_object_or_404(Course, id=pk)
        enrollments = Enrollment.objects.filter(course=course)
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    def delete(self, request, pk):
        course = get_object_or_404(Course, id=pk)
        Enrollment.objects.filter(course=course).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
