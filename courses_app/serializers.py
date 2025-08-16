from rest_framework import serializers
from .models import Course, Lesson, Material

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'


class MaterialSerializer(serializers.ModelSerializer):

    file = serializers.FileField(use_url=True)

    class Meta:
        model = Material
        fields = '__all__'
