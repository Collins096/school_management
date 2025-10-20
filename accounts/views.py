from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout, get_user_model
from django.contrib.auth.decorators import login_required, user_passes_test
from django.urls import reverse_lazy

from .forms import CustomUserCreationForm, AnnouncementForm
from core.models import CustomUser, Announcement, Course, StudentCourseRegistration  # ✅ Added StudentCourseRegistration

User = get_user_model()

# ---------------------------
# ✅ USER MANAGEMENT VIEWS
# ---------------------------

def register_student(request):
    return register_user(request, role='student')

def register_teacher(request):
    return register_user(request, role='teacher')

def register_staff(request):
    return register_user(request, role='staff')

def register_user(request, role):
    """Generic registration view for all user roles."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = role
            user.save()
            messages.success(request, f"{role.capitalize()} account created successfully! You can now log in.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()

    return render(request, 'accounts/register.html', {'form': form, 'role': role.capitalize()})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        if next_url:
            return next_url
        user = self.request.user
        if user.role == 'student':
            return reverse_lazy('student_dashboard')
        elif user.role == 'teacher':
            return reverse_lazy('teacher_dashboard')
        elif user.role == 'staff':
            return reverse_lazy('staff_dashboard')
        else:
            return reverse_lazy('home')


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')


def is_admin(user):
    """Allow both superusers and staff members to manage users."""
    return user.is_superuser or user.role == 'staff'


@login_required
@user_passes_test(is_admin)
def view_users(request):
    users = CustomUser.objects.all().order_by('-date_joined')
    return render(request, 'dashboards/view_users.html', {'users': users})


@login_required
@user_passes_test(is_admin)
def add_user(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        email = request.POST.get("email")
        role = request.POST.get("role")
        password = request.POST.get("password")

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            user = CustomUser.objects.create_user(username=username, email=email, role=role)
            user.set_password(password)
            user.save()
            messages.success(request, f"User '{user.username}' added successfully.")
            return redirect('view_users')

    return render(request, 'dashboards/add_user.html')


@login_required
@user_passes_test(is_admin)
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        role = request.POST.get("role")
        password = request.POST.get("password")

        if User.objects.exclude(id=user_id).filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('edit_user', user_id=user.id)

        user.username = username
        user.email = email
        user.role = role
        if password:
            user.set_password(password)

        user.save()
        messages.success(request, f"User '{user.username}' updated successfully!")
        return redirect('view_users')

    return render(request, 'dashboards/edit_user.html', {'user': user})


@login_required
@user_passes_test(is_admin)
def delete_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f"User '{username}' deleted successfully.")
        return redirect('view_users')

    return render(request, 'dashboards/delete_user.html', {'user': user})


# ---------------------------
# ✅ ANNOUNCEMENT MANAGEMENT VIEWS
# ---------------------------

@login_required
def announcements_list(request):
    announcements = Announcement.objects.order_by('-created_at')
    return render(request, 'accounts/announcements_list.html', {'announcements': announcements})


@login_required
def add_announcement(request):
    if not (request.user.is_superuser or request.user.role == 'staff'):
        messages.error(request, "You are not authorized to add announcements.")
        return redirect('announcements_list')

    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            ann = form.save(commit=False)
            ann.posted_by = request.user
            ann.save()
            messages.success(request, "Announcement posted successfully.")
            return redirect('announcements_list')
    else:
        form = AnnouncementForm()
    return render(request, 'accounts/add_announcement.html', {'form': form})


@login_required
def edit_announcement(request, pk):
    if not (request.user.is_superuser or request.user.role == 'staff'):
        messages.error(request, "You are not authorized to edit announcements.")
        return redirect('announcements_list')

    ann = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=ann)
        if form.is_valid():
            form.save()
            messages.success(request, "Announcement updated successfully.")
            return redirect('announcements_list')
    else:
        form = AnnouncementForm(instance=ann)
    return render(request, 'accounts/edit_announcement.html', {'form': form, 'announcement': ann})


@login_required
def delete_announcement(request, pk):
    if not (request.user.is_superuser or request.user.role == 'staff'):
        messages.error(request, "You are not authorized to delete announcements.")
        return redirect('announcements_list')

    ann = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        ann.delete()
        messages.success(request, "Announcement deleted successfully.")
        return redirect('announcements_list')
    return render(request, 'accounts/delete_announcement.html', {'announcement': ann})


@login_required
def student_announcements_list(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'accounts/student_announcements_list.html', {'announcements': announcements})


# ---------------------------
# ✅ STUDENT COURSES
# ---------------------------

@login_required
def student_courses(request):
    """Display all courses a student is enrolled in."""
    student = request.user
    registrations = StudentCourseRegistration.objects.filter(student=student)
    return render(request, 'dashboards/student_courses.html', {'registrations': registrations})


@login_required
def add_student_course(request):
    """Allow a student to enroll in a course by clicking a register button."""
    # If user clicked "Register" on a course
    if request.method == 'POST':
        course_id = request.POST.get('course_id')
        try:
            course = Course.objects.get(id=course_id)
            registration, created = StudentCourseRegistration.objects.get_or_create(
                student=request.user, course=course
            )
            if created:
                messages.success(request, f"You have successfully registered for {course.name}. Awaiting approval.")
            else:
                messages.info(request, f"You are already registered for {course.name}.")
        except Course.DoesNotExist:
            messages.error(request, "Course not found.")
        return redirect('add_student_course')

    # For GET request → show all courses
    courses = Course.objects.all()
    registered_courses = StudentCourseRegistration.objects.filter(student=request.user).values_list('course_id', flat=True)
    return render(request, 'dashboards/add_student_course.html', {
        'courses': courses,
        'registered_courses': registered_courses,
    })



@login_required
def remove_student_course(request, registration_id):
    """Allow a student to unregister from a course."""
    registration = get_object_or_404(StudentCourseRegistration, id=registration_id, student=request.user)
    registration.delete()
    messages.info(request, f"You have successfully unregistered from {registration.course.name}.")
    return redirect('student_courses')


# ---------------------------
# ✅ STAFF COURSE APPROVAL
# ---------------------------

@login_required
def staff_courses(request):
    """Show all pending student course registrations."""
    registrations = StudentCourseRegistration.objects.select_related('student', 'course').all()
    return render(request, 'dashboards/staff_courses.html', {'registrations': registrations})


@login_required
def approve_course(request, registration_id):
    registration = get_object_or_404(StudentCourseRegistration, id=registration_id)
    registration.approved = True
    registration.save()
    messages.success(request, f"Approved {registration.student.username}'s enrollment in {registration.course.name}.")
    return redirect('staff_courses')


@login_required
def reject_course(request, registration_id):
    registration = get_object_or_404(StudentCourseRegistration, id=registration_id)
    registration.delete()
    messages.warning(request, f"Rejected {registration.student.username}'s enrollment in {registration.course.name}.")
    return redirect('staff_courses')
