from django.contrib import admin
from django.urls import path, include
from core import views  # ✅ this is the key line

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # homepage
    path('accounts/', include('accounts.urls')),  # registration + login

    # dashboards
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),
]
