from django.urls import path
from . import views  # All views (users + announcements + courses) are in accounts/views.py

urlpatterns = [
    # 🧑‍🎓 REGISTRATION ROUTES
    path('register/student/', views.register_student, name='register_student'),
    path('register/teacher/', views.register_teacher, name='register_teacher'),
    path('register/staff/', views.register_staff, name='register_staff'),

    # 🔐 AUTHENTICATION ROUTES
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),

    # 👥 USER MANAGEMENT ROUTES
    path('view-users/', views.view_users, name='view_users'),
    path('add-user/', views.add_user, name='add_user'),
    path('edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),

    # 📢 ADMIN ANNOUNCEMENT ROUTES
    path('announcements/', views.announcements_list, name='announcements_list'),
    path('announcements/add/', views.add_announcement, name='add_announcement'),
    path('announcements/edit/<int:pk>/', views.edit_announcement, name='edit_announcement'),
    path('announcements/delete/<int:pk>/', views.delete_announcement, name='delete_announcement'),

    # 🎓 STUDENT ANNOUNCEMENT VIEW (Read-only)
    path('student/announcements/', views.student_announcements_list, name='student_announcements_list'),

    # 📘 STUDENT COURSES PAGE (New)
    path('student/courses/', views.student_courses, name='student_courses'),

    # 🎓 Student Course Management
    path('student/courses/', views.student_courses, name='student_courses'),
    path('student/courses/add/', views.add_student_course, name='add_student_course'),
    path('student/courses/remove/<int:registration_id>/', views.remove_student_course, name='remove_student_course'),

    # 👩‍💼 STAFF COURSE MANAGEMENT
    path('staff/courses/', views.staff_courses, name='staff_courses'),
    path('staff/approve/<int:registration_id>/', views.approve_course, name='approve_course'),
    path('staff/reject/<int:registration_id>/', views.reject_course, name='reject_course'),


]
