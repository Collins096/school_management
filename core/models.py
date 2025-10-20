from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings


# ==============================
# ✅ Custom User Model
# ==============================
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('staff', 'Staff'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')

    def __str__(self):
        return f"{self.username} ({self.role})"


# ==============================
# ✅ Announcements Model
# ==============================
class Announcement(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    posted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Links to CustomUser
        on_delete=models.CASCADE,
        related_name='announcements'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# ==============================
# ✅ Courses and Registration Models
# ==============================
class Course(models.Model):
    CATEGORY_CHOICES = [
        ('STEM', 'STEM'),
        ('Humanities', 'Humanities'),
        ('IT', 'Information Technology'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    code = models.CharField(max_length=10, unique=True, default='TEMP')


    def __str__(self):
        return self.name


class StudentCourseRegistration(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'student'},
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    approved = models.BooleanField(default=False)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.course.name}"
