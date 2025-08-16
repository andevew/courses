from urllib import request
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .permissions import IsEnrolled
from .models import Course, Lesson
from .serializers import CourseSerializer, LessonSerializer, MaterialSerializer
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser

@extend_schema(tags=['Courses'])
@extend_schema_view(
    get = extend_schema(
        summary="List all courses",
    ),
    post = extend_schema(
        summary="Create a new course",
    )
)
class CourseList(APIView):

    serializer_class = CourseSerializer
    permission_classes = [AllowAny]

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]
        return [AllowAny()]

    def get(self, request):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)


    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Courses'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get course details"
    ),
    put = extend_schema(
        summary = "Edit course details"
    ),
    delete = extend_schema(
        summary = "Delete course"
    )
)
class CourseDetail(APIView):

    serializer_class = CourseSerializer

    permission_classes = [AllowAny]

    def get_permissions(self):
        if self.request.method in ["PUT", "DELETE"]:
            return [IsAdminUser()]
        return [AllowAny()]

    def get(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    def put(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=['Courses'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get all lessons for a course"
    ),
    post = extend_schema(
        summary = "Create a new lesson for a course"
    ),
    delete = extend_schema(
        summary = "Delete all lessons for a course"
    )
)
class CourseLessons(APIView):

    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method in ["POST", "DELETE"]:
            return [IsAdminUser()]  
        return [IsAuthenticated()]


    def get(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        lessons = course.lessons.all()  
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data)

    def post(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        data = request.data.copy()
        data['course'] = pk
        serializer = LessonSerializer(data=data)
        if serializer.is_valid():
            serializer.save(course=course)  
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        course.lessons.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=['Lessons'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get lesson details"
    ),
    put = extend_schema(
        summary = "Edit lesson details"
    ),
    delete = extend_schema(
        summary = "Delete lesson"
    )
)
class LessonDetail(APIView):

    serializer_class = LessonSerializer
    permission_classes = [IsEnrolled]

    def get_permissions(self):
        if self.request.method in ["PUT", "DELETE"]:
            return [IsAdminUser()]
        return [IsEnrolled()]

    def get(self, request, course_pk, lesson_pk):
        lesson = get_object_or_404(Lesson, pk=lesson_pk, course_id=course_pk)
        serializer = LessonSerializer(lesson)
        return Response(serializer.data)

    def put(self, request, course_pk, lesson_pk):
        lesson = get_object_or_404(Lesson, pk=lesson_pk, course_id=course_pk)
        serializer = LessonSerializer(lesson, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, course_pk, lesson_pk):
        lesson = get_object_or_404(Lesson, pk=lesson_pk, course_id=course_pk)
        lesson.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@extend_schema(tags=['Materials'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get material details"
    ),
    put = extend_schema(
        summary = "Edit material details"
    ),
    delete = extend_schema(
        summary = "Delete material"
    )
)
class MaterialDetail(APIView):

    serializer_class = MaterialSerializer

    permission_classes = [IsEnrolled]

    def get_permissions(self):
        if self.request.method in ["PUT", "DELETE"]:
            return [IsAdminUser()]
        return [IsEnrolled()]

    def get_object(self, course_pk, lesson_pk, material_pk):
        lesson = get_object_or_404(Lesson, pk=lesson_pk, course_id=course_pk)
        material = get_object_or_404(lesson.materials.all(), pk=material_pk)
        return material

    def get(self, request, course_pk, lesson_pk, material_pk):
        material = self.get_object(course_pk, lesson_pk, material_pk)
        serializer = MaterialSerializer(material)
        return Response(serializer.data)

    def put(self, request, course_pk, lesson_pk, material_pk):
        material = self.get_object(course_pk, lesson_pk, material_pk)
        serializer = MaterialSerializer(material, data=request.data, files=request.FILES)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, course_pk, lesson_pk, material_pk):
        material = self.get_object(course_pk, lesson_pk, material_pk)
        material.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

@extend_schema(tags=['Materials'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get all materials for a lesson"
    ),
    post = extend_schema(
        summary = "Create a new material for a lesson"
    )
)
class MaterialList(APIView):

    serializer_class = MaterialSerializer
    permission_classes = [IsEnrolled]


    def get_permissions(self):
        if self.request.method in ["POST", "DELETE"]:
            return [IsAdminUser()]
        return [IsEnrolled()]

    def get_object(self, course_pk, lesson_pk):
        return get_object_or_404(Lesson, pk=lesson_pk, course_id=course_pk)

    def get(self, request, course_pk, lesson_pk):
        lesson = self.get_object(course_pk, lesson_pk)
        materials = lesson.materials.all()
        serializer = MaterialSerializer(materials, many=True)
        return Response(serializer.data)

    def post(self, request, course_pk, lesson_pk):
        lesson = self.get_object(course_pk, lesson_pk)
        request.data['lesson'] = lesson_pk
        serializer = MaterialSerializer(data=request.data)  
        if serializer.is_valid():
            serializer.save(lesson=lesson)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
