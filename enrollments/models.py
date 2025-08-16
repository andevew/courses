from django.db import models



class Enrollment(models.Model):
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey('courses_app.Course', on_delete=models.CASCADE, related_name='enrollments')
    created_at = models.DateTimeField(auto_now_add=True)  

    class Meta:
        unique_together = ('user', 'course')  

    def __str__(self):
        return f"{self.user.username} -> {self.course.title}"
