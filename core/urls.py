from django.urls import path
from . import views

urlpatterns = [
    # ---------- HOME ----------
    path('', views.home, name='home'),

    # ---------- LOGIN ROUTES ----------
    path('login/student/', views.student_login, name='student_login'),
    path('login/teacher/', views.teacher_login, name='teacher_login'),
    path('login/staff/', views.staff_login, name='staff_login'),

    # ---------- DASHBOARDS ----------
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
    path('dashboard/teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('dashboard/staff/', views.staff_dashboard, name='staff_dashboard'),

    # ---------- STUDENT COURSE REGISTRATION ----------
    path('student/courses/', views.student_courses_list, name='student_courses_list'),
    path('student/courses/register/<int:course_id>/', views.register_course, name='register_course'),

    # ---------- STAFF COURSE APPROVAL ----------
    path('staff/courses/', views.staff_courses, name='staff_courses'),
    path('staff/approve/<int:registration_id>/', views.approve_course, name='approve_course'),
    path('staff/reject/<int:registration_id>/', views.reject_course, name='reject_course'),
]
