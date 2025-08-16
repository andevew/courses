# models.py
from django.db import models

class Course(models.Model):

    class Status(models.IntegerChoices):
        NEW = 1, 'New',
        DISCOUNT = 2, 'Discount',
        DEFAULT = 3, 'Default'

    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.IntegerField(choices=Status.choices, default=Status.DEFAULT)


    def __str__(self):
        return self.title
    


class Lesson(models.Model):
    course = models.ForeignKey(Course, related_name='lessons', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    content = models.TextField(max_length=5000)
    status = models.IntegerField(choices=Course.Status.choices, default=Course.Status.DEFAULT)

    def __str__(self):
        return self.title
    

class Material(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='materials')
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='materials/')

    def __str__(self):
        return f"{self.title} | {self.lesson.title}"
